async function snap(){
  const mint = document.getElementById('mint').value || 'SoLdeadbeef';
  const r = await fetch(`http://localhost:8808/tokens/snapshot?mint=${encodeURIComponent(mint)}&window=24h`);
  const j = await r.json();
  document.getElementById('out').textContent = JSON.stringify(j, null, 2);
}