import { createHmac, timingSafeEqual } from 'node:crypto';
import { Router } from 'express';
import type { Pool } from 'pg';
import { z } from 'zod';

export function createIntegrationRouter(pool:Pool){
 const router=Router();
 const integrationRole=(req:any,res:any,next:any)=>['hr_officer','payroll_specialist','administrator'].includes(req.actor?.role)?next():res.status(403).json({error:{code:'FORBIDDEN',message:'This role cannot access integration jobs.'}});
 router.use(integrationRole);
 router.post('/mock/jobs',async(req,res,next)=>{try{
  const input=z.object({provider:z.enum(['mock_email','mock_calendar','mock_storage']),idempotency_key:z.string().min(8).max(100),payload:z.record(z.string(),z.unknown())}).parse(req.body);
  const q=await pool.query(`INSERT INTO integration_jobs(provider,idempotency_key,payload,status,attempts,delivered_at) VALUES($1,$2,$3,'pending',0,NULL) ON CONFLICT(idempotency_key) DO NOTHING RETURNING id,provider,idempotency_key,status,attempts,created_at,delivered_at`,[input.provider,input.idempotency_key,input.payload]);
  if(q.rowCount){res.status(202).json({data:q.rows[0],replayed:false,notice:'Mock adapter accepted the event; no email, calendar invite, or file was sent.'});return;}
  const prior=await pool.query('SELECT id,provider,idempotency_key,status,attempts,created_at,delivered_at FROM integration_jobs WHERE idempotency_key=$1',[input.idempotency_key]);
  if(prior.rows[0].provider!==input.provider){res.status(409).json({error:{code:'IDEMPOTENCY_CONFLICT',message:'This idempotency key was used for a different provider.'}});return;}
  res.status(202).json({data:prior.rows[0],replayed:true,notice:'Previously accepted mock event.'});
 }catch(e){next(e);}});
 router.post('/mock/webhook',async(req,res)=>{
  const secret=process.env.MOCK_WEBHOOK_SECRET;
  const signature=req.header('x-peoplecore-signature')??'';
  if(!secret){res.status(503).json({error:{code:'WEBHOOK_DISABLED',message:'Webhook verification secret is not configured.'}});return;}
  const raw=(req as typeof req & {rawBody?:Buffer}).rawBody??Buffer.from(JSON.stringify(req.body));const expected=createHmac('sha256',secret).update(raw).digest('hex');
  const a=Buffer.from(signature),b=Buffer.from(expected);
  if(a.length!==b.length||!timingSafeEqual(a,b)){res.status(401).json({error:{code:'INVALID_SIGNATURE',message:'Webhook signature is invalid.'}});return;}
  res.status(202).json({accepted:true});
 });
 router.get('/mock/jobs',async(_req,res,next)=>{try{const q=await pool.query('SELECT id,provider,idempotency_key,status,attempts,last_error,created_at,delivered_at FROM integration_jobs ORDER BY created_at DESC LIMIT 50');res.json({data:q.rows});}catch(e){next(e);}});
 return router;
}
