import { beforeEach, describe, expect, it, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import Home from '../page';

const payload=(data:unknown)=>({ok:true,json:async()=>data});
beforeEach(()=>{let call=0;vi.stubGlobal('fetch',vi.fn(async()=>{call++;return payload(call===1?{access_token:'test-token'}:{data:{first_name:'Ava',last_name:'Rao',employee_number:'PC-0001'}});}));});
describe('PeopleCore employee workspace',()=>{
 it('renders the interactive modules and loads the signed-in employee profile',async()=>{
   render(<Home/>);
   expect(await screen.findByRole('heading',{name:'Welcome, Ava.'})).toBeTruthy();
   for(const label of ['Overview','Attendance','Leave','Directory','Payroll','Reviews','Documents']) expect(screen.getByRole('button',{name:label})).toBeTruthy();
   expect(screen.getByText(/synthetic demo data/i)).toBeTruthy();
 });
});
