import axios from 'axios';
export const api=axios.create({baseURL:'/api'});
export type Project={id:number;name:string;description:string;created_at:string};
export type Dataset={id:number;project_id:number|null;name:string;rows:number;columns:string[];created_at:string};
export type Experiment={id:number;name:string;algorithm:string;target:string;status:string;metrics:Record<string,number>;created_at:string};
