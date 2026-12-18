"""Trilingual dashboard page (EN default, PT, ES)."""
PAGE = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 2030 — Robotaxi Fleet Simulator</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;color:#f8fafc;background:radial-gradient(900px 520px at 8%% -10%%,#22d3ee55,transparent),radial-gradient(760px 520px at 108%% 112%%,#22d3ee33,transparent),#070b14}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#e2e8f0;font-weight:800;cursor:pointer}
.pill button.on{background:#22d3ee;color:#0b0f1a}.brand{padding:8px 12px;font-weight:900;letter-spacing:.04em}
h1{font-size:clamp(30px,5vw,54px);margin:20px 0 6px;line-height:1.05}.sub{color:#cbd5e1;max-width:760px;line-height:1.55;font-size:17px}
.layout{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:18px}.hero{order:2}
@media(max-width:820px){.layout{grid-template-columns:1fr}.hero{grid-row:auto;order:0}}
.card{background:rgba(255,255,255,.065);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px);margin-top:18px;min-width:0}
.hero-art{width:100%%;max-width:460px;height:auto}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}
.kpi{border-radius:20px;padding:16px;background:linear-gradient(150deg,rgba(255,255,255,.1),rgba(255,255,255,.03));border:1px solid #22d3ee66;min-width:0}
.kpi b{display:block;font-size:clamp(24px,4vw,38px);color:#22d3ee;overflow-wrap:anywhere}.kpi span{color:#cbd5e1;font-size:13px;line-height:1.35;display:block}
.row{display:flex;flex-wrap:wrap;gap:8px 14px;justify-content:space-between;align-items:center;padding:14px 16px;border-radius:18px;background:rgba(255,255,255,.055);margin-top:10px}
.row .det{color:#cbd5e1;font-size:14px;flex:1 1 260px;line-height:1.45}
.badge{border-radius:999px;padding:5px 12px;font-weight:800;font-size:13px;background:rgba(255,255,255,.1)}
.badge.good{color:#4ade80}.badge.watch{color:#facc15}.badge.critical{color:#f87171}
.bar{height:10px;border-radius:99px;background:rgba(255,255,255,.14);overflow:hidden;flex:1 1 120px;min-width:90px}.bar i{display:block;height:100%%;background:linear-gradient(90deg,#22d3ee,#fff)}
textarea{width:100%%;min-height:150px;border-radius:16px;border:1px solid rgba(255,255,255,.22);background:#0a0f1c;color:#f1f5f9;padding:14px;font-family:ui-monospace,monospace;font-size:13px}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:900;background:#22d3ee;color:#0b0f1a;cursor:pointer;margin:12px 8px 0 0}
.btn.ghost{background:rgba(255,255,255,.1);color:#f8fafc}.note{color:#a8b6c8;font-size:14px;line-height:1.6;margin-top:16px}
h2{margin:0 0 14px;font-size:22px}
</style></head><body><div class="wrap">
<header><div class="pill"><span class="brand">ARA 2030</span><span class="brand" data-i18n="local"></span></div>
<nav class="pill" aria-label="Language"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="layout">
<section class="card hero"><svg viewBox="0 0 380 190" class="hero-art" aria-hidden="true"><circle cx="40" cy="30" r="5" fill="#22d3ee" opacity="0.45"/><circle cx="93" cy="67" r="8" fill="#22d3ee" opacity="0.6"/><circle cx="146" cy="104" r="11" fill="#22d3ee" opacity="0.75"/><circle cx="199" cy="141" r="5" fill="#22d3ee" opacity="0.8999999999999999"/><circle cx="252" cy="48" r="8" fill="#22d3ee" opacity="0.45"/><circle cx="305" cy="85" r="11" fill="#22d3ee" opacity="0.6"/><circle cx="58" cy="122" r="5" fill="#22d3ee" opacity="0.75"/><circle cx="111" cy="159" r="8" fill="#22d3ee" opacity="0.8999999999999999"/><circle cx="164" cy="66" r="11" fill="#22d3ee" opacity="0.45"/><circle cx="217" cy="103" r="5" fill="#22d3ee" opacity="0.6"/><circle cx="270" cy="140" r="8" fill="#22d3ee" opacity="0.75"/><circle cx="323" cy="47" r="11" fill="#22d3ee" opacity="0.8999999999999999"/><circle cx="76" cy="84" r="5" fill="#22d3ee" opacity="0.45"/><circle cx="129" cy="121" r="8" fill="#22d3ee" opacity="0.6"/><circle cx="182" cy="158" r="11" fill="#22d3ee" opacity="0.75"/><circle cx="235" cy="65" r="5" fill="#22d3ee" opacity="0.8999999999999999"/><circle cx="288" cy="102" r="8" fill="#22d3ee" opacity="0.45"/><circle cx="41" cy="139" r="11" fill="#22d3ee" opacity="0.6"/><path d="M50 150 L140 90 L230 120 L330 40" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="8 8"/><circle cx="50" cy="150" r="11" fill="#fff"/><circle cx="330" cy="40" r="11" fill="#22d3ee"/></svg></section>
<section class="card"><h2 data-i18n="metrics"></h2><div class="kpis" id="kpis"></div></section>
<section class="card"><h2 data-i18n="items"></h2><div id="rows"></div></section>
</div>
<section class="card"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input" spellcheck="false"></textarea><br>
<button class="btn" id="run" data-i18n="run"></button><button class="btn ghost" id="demoBtn" data-i18n="demo"></button>
<p id="msg" class="note" role="status"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={"en": {"title": "Robotaxi Fleet Simulator", "subtitle": "Dispatch, empty miles and charging queues — simulated trip by trip, offline.", "metrics": "Key numbers", "items": "Breakdown", "score": "score", "good": "good", "watch": "watch", "critical": "critical", "tryhint": "Paste JSON like the example file and run it locally — nothing leaves this machine.", "run": "Run scenario", "demo": "Reload demo", "limits": "Honest limits: a local toy-grid simulation with a greedy dispatcher and fixed energy use. It does not operate vehicles and does not replace fleet engineering, safety validation or the transport authority.", "ok": "Scenario updated.", "err": "Invalid JSON or scenario.", "local": "Local only · 127.0.0.1", "try": "Try your own scenario", "m_trips_served": "Trips served", "m_empty_km": "Empty km", "m_loaded_km": "Loaded km", "m_empty_share_pct": "Empty share (%)", "m_avg_wait_proxy_min": "Wait proxy (min)", "m_vehicles_to_charge": "Vehicles to charge"}, "pt": {"title": "Simulador de Frota de Robotáxis", "subtitle": "Despacho, quilômetros vazios e fila de recarga — simulados viagem a viagem, offline.", "metrics": "Números-chave", "items": "Detalhamento", "score": "nota", "good": "bom", "watch": "atenção", "critical": "crítico", "tryhint": "Cole um JSON como o do arquivo de exemplo e rode localmente — nada sai desta máquina.", "run": "Rodar cenário", "demo": "Recarregar demo", "limits": "Limites honestos: simulação local em grade simplificada, com despachante guloso e consumo fixo de energia. Não opera veículos e não substitui engenharia de frotas, validação de segurança nem o órgão de transporte.", "ok": "Cenário atualizado.", "err": "JSON ou cenário inválido.", "local": "Só local · 127.0.0.1", "try": "Teste seu próprio cenário", "m_trips_served": "Viagens atendidas", "m_empty_km": "Km vazios", "m_loaded_km": "Km com passageiro", "m_empty_share_pct": "Parcela vazia (%)", "m_avg_wait_proxy_min": "Espera estimada (min)", "m_vehicles_to_charge": "Veículos p/ recarga"}, "es": {"title": "Simulador de Flota de Robotaxis", "subtitle": "Despacho, kilómetros vacíos y cola de carga — simulados viaje a viaje, sin conexión.", "metrics": "Cifras clave", "items": "Detalle", "score": "nota", "good": "bueno", "watch": "atención", "critical": "crítico", "tryhint": "Pega un JSON como el del archivo de ejemplo y ejecútalo localmente — nada sale de esta máquina.", "run": "Ejecutar escenario", "demo": "Recargar demo", "limits": "Límites honestos: simulación local en cuadrícula simplificada, con despachador voraz y consumo fijo de energía. No opera vehículos y no sustituye la ingeniería de flotas, la validación de seguridad ni a la autoridad de transporte.", "ok": "Escenario actualizado.", "err": "JSON o escenario no válido.", "local": "Solo local · 127.0.0.1", "try": "Prueba tu propio escenario", "m_trips_served": "Viajes atendidos", "m_empty_km": "Km vacíos", "m_loaded_km": "Km con pasajero", "m_empty_share_pct": "Proporción vacía (%)", "m_avg_wait_proxy_min": "Espera estimada (min)", "m_vehicles_to_charge": "Vehículos a cargar"}};
const DEMO_INPUT={"reserve_pct": 18, "chargers": 2, "vehicles": [{"id": "RT-01", "x": 1, "y": 2, "battery_pct": 86}, {"id": "RT-02", "x": 6, "y": 5, "battery_pct": 64}, {"id": "RT-03", "x": 3, "y": 8, "battery_pct": 41}, {"id": "RT-04", "x": 9, "y": 1, "battery_pct": 92}], "trips": [{"id": "T1", "from": [2, 3], "to": [7, 6], "passengers": 1}, {"id": "T2", "from": [8, 2], "to": [5, 9], "passengers": 2}, {"id": "T3", "from": [3, 7], "to": [1, 1], "passengers": 1}, {"id": "T4", "from": [6, 6], "to": [9, 9], "passengers": 3}, {"id": "T5", "from": [0, 5], "to": [4, 4], "passengers": 1}, {"id": "T6", "from": [9, 8], "to": [2, 8], "passengers": 2}]};
let lang=localStorage.getItem("ara2030-lang")||"en"; if(!I18N[lang])lang="en";
let data=null;
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function fmt(v){return (typeof v==="number")?(Math.round(v*100)/100).toString():String(v);}
function render(){if(!data)return;const t=I18N[lang];
 document.getElementById("kpis").innerHTML=Object.keys(data.metrics).map(function(k){
  return '<div class="kpi"><b>'+esc(fmt(data.metrics[k]))+'</b><span>'+esc(t["m_"+k]||k)+'</span></div>';}).join("");
 document.getElementById("rows").innerHTML=data.items.map(function(it){
  const sc=Math.max(0,Math.min(100,it.score));
  return '<div class="row"><strong>'+esc(it.name)+'</strong><span class="badge '+esc(it.status)+'">'+esc(t[it.status]||it.status)+' · '+t.score+' '+fmt(it.score)+'</span><span class="bar"><i style="width:'+sc+'%"></i></span><span class="det">'+esc(it.detail)+'</span></div>';}).join("");}
function apply(){document.documentElement.lang=(lang==="pt"?"pt-BR":lang);
 document.querySelectorAll("[data-i18n]").forEach(function(e){e.textContent=I18N[lang][e.dataset.i18n]||"";});
 document.querySelectorAll("[data-lang]").forEach(function(b){b.classList.toggle("on",b.dataset.lang===lang);});
 render();}
document.querySelectorAll("[data-lang]").forEach(function(b){b.onclick=function(){lang=b.dataset.lang;localStorage.setItem("ara2030-lang",lang);apply();};});
function loadDemo(){fetch("/api/demo").then(function(r){return r.json();}).then(function(d){data=d;apply();});}
document.getElementById("demoBtn").onclick=loadDemo;
document.getElementById("run").onclick=function(){
 fetch("/api/simulate",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value})
 .then(function(r){if(!r.ok)throw new Error("bad");return r.json();})
 .then(function(d){data=d;render();document.getElementById("msg").textContent=I18N[lang].ok;})
 .catch(function(){document.getElementById("msg").textContent=I18N[lang].err;});};
document.getElementById("input").value=JSON.stringify(DEMO_INPUT,null,2);
apply();loadDemo();
</script></body></html>
'''
