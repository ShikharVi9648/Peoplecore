import { Pool } from 'pg';

const pool=new Pool({connectionString:process.env.DATABASE_URL});
const idleMs=Number(process.env.WORKER_POLL_MS??1000);
let stopping=false;
async function workOne(){
 const client=await pool.connect();
 try{
  await client.query('BEGIN');
  const q=await client.query(`SELECT id,provider,payload,attempts FROM integration_jobs WHERE status IN ('pending','failed') AND attempts<3 AND next_attempt_at<=now() ORDER BY created_at FOR UPDATE SKIP LOCKED LIMIT 1`);
  if(!q.rowCount){await client.query('COMMIT');return false;}
  const job=q.rows[0],attempt=Number(job.attempts)+1,payload=job.payload??{};
  const failures=Math.max(0,Math.min(2,Number(payload.failures_before_success??0)));
  const failed=attempt<=failures;
  await client.query(`UPDATE integration_jobs SET attempts=$2,status=$3,last_error=$4,delivered_at=CASE WHEN $3='delivered' THEN now() ELSE NULL END,next_attempt_at=now()+($5::text||' seconds')::interval WHERE id=$1`,[job.id,attempt,failed?'failed':'delivered',failed?'Synthetic provider failure; retry scheduled.':null,Math.min(60,2**attempt)]);
  await client.query('COMMIT');
  console.log(JSON.stringify({event:'mock_integration_processed',job_id:job.id,provider:job.provider,attempt,status:failed?'failed':'delivered'}));
  return true;
 }catch(error){await client.query('ROLLBACK');console.error(JSON.stringify({event:'integration_worker_error',error:String(error)}));return false;}
 finally{client.release();}
}
async function main(){console.log(JSON.stringify({event:'worker_started',poll_ms:idleMs}));while(!stopping){const didWork=await workOne();if(!didWork)await new Promise(r=>setTimeout(r,idleMs));}await pool.end();}
process.on('SIGTERM',()=>{stopping=true;});process.on('SIGINT',()=>{stopping=true;});
void main();
