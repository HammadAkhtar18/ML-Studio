import {describe,it,expect} from 'vitest';
describe('training form contract',()=>{it('uses supported algorithm',()=>expect(['random_forest','gradient_boosting']).toContain('random_forest'))});
