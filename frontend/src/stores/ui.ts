import {create} from 'zustand';
type State={dark:boolean;toggleTheme:()=>void}; export const useUi=create<State>((set)=>({dark:localStorage.theme==='dark',toggleTheme:()=>set(s=>{const dark=!s.dark; localStorage.theme=dark?'dark':'light'; document.documentElement.classList.toggle('dark',dark); return {dark}})}));
