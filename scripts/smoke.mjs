const base=process.env.API_URL??'http://localhost:4001/api/v1';
const check=async(label,condition)=>{if(!condition)throw new Error(`Smoke check failed: ${label}`);console.log(`PASS ${label}`);};
const wait=ms=>new Promise(resolve=>setTimeout(resolve,ms));
let health;for(let attempt=0;attempt<30;attempt++){try{health=await fetch('http://localhost:4001/health');if(health.ok)break;}catch{}await wait(1000);}
check('API health',Boolean(health?.ok));
const ready=await fetch('http://localhost:4001/ready');check('database readiness',ready.ok);
const anonymous=await fetch(`${base}/employees/me`);check('unauthenticated request denied',anonymous.status===401);
const login=async(role)=>{const r=await fetch(`${base}/auth/demo`,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({role})});if(!r.ok)throw new Error(`Demo login failed for ${role}`);return r.json();};
const employee=await login('employee');const hr=await login('hr_officer');
const profile=await fetch(`${base}/employees/me`,{headers:{authorization:`Bearer ${employee.access_token}`}});const profileJson=await profile.json();check('employee self-service profile',profile.ok&&profileJson.data?.employee_number);
const denied=await fetch(`${base}/employees`,{headers:{authorization:`Bearer ${employee.access_token}`}});check('employee denied HR directory',denied.status===403);
const directory=await fetch(`${base}/employees`,{headers:{authorization:`Bearer ${hr.access_token}`}});const directoryJson=await directory.json();check('HR directory access',directory.ok&&Array.isArray(directoryJson.data));
const analytics=await fetch('http://localhost:8002/health');check('analytics health',analytics.ok);
const payroll=await fetch('http://localhost:8001/health');check('payroll health',payroll.ok);
console.log('Smoke checks passed. Use the UI for write-flow demonstrations.');
