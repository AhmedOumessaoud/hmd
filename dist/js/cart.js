import{products}from './products.js';
const key='hmd-cart-v1';let saved={};try{saved=JSON.parse(localStorage.getItem(key))||{}}catch{}
export const validQuantity=v=>Number.isSafeInteger(Number(v))&&Number(v)>=0&&Number(v)<=999999;
export let cart=Object.fromEntries(products.map(p=>[p.id,validQuantity(saved[p.id])?Number(saved[p.id]):0]));
export function setQuantity(id,v){if(!Object.hasOwn(cart,id)||!validQuantity(v))return false;cart[id]=Number(v);try{localStorage.setItem(key,JSON.stringify(cart))}catch{}window.dispatchEvent(new Event('cartchange'));return true}
export function clearCart(){products.forEach(p=>cart[p.id]=0);try{localStorage.setItem(key,JSON.stringify(cart))}catch{}window.dispatchEvent(new Event('cartchange'))}
export const total=()=>Object.values(cart).reduce((a,b)=>a+b,0);
export const selected=()=>products.filter(p=>cart[p.id]>0).map(p=>({...p,quantity:cart[p.id]}));
