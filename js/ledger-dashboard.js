const horizon = 'https://horizon.stellar.org/';
const el = id => document.getElementById(id);
const unit = 10000000n;
function amount(value) {
  if (!/^\d+(\.\d{1,7})?$/.test(value)) throw Error('Invalid Stellar amount');
  const [whole, fraction = ''] = value.split('.');
  return BigInt(whole) * unit + BigInt(fraction.padEnd(7, '0'));
}
function show(value) {
  const digits = String(value % unit).padStart(7, '0').replace(/0+$/, '');
  return (value / unit).toLocaleString('en-US') + (digits ? '.' + digits : '');
}
async function read(url) {
  const response = await fetch(url, {cache:'no-store', signal:AbortSignal.timeout(15000)});
  if (!response.ok) throw Error('Data unavailable');
  return response.json();
}
function node(tag, cls, label) {
  const item = document.createElement(tag);
  item.className = cls;
  item.textContent = label;
  return item;
}
function authority(account) {
  const weights = account.signers.map(s => s.weight).filter(Boolean).sort((a,b) => b-a);
  let needed = Math.max(1,account.thresholds.med_threshold);
  const count = weights.findIndex(w => (needed -= w) <= 0) + 1;
  return count ? count + ' of ' + weights.length + ' for payments' : 'Payments locked';
}
async function refresh() {
  const status = el('ledgerStatus');
  el('refreshLedger').disabled = true;
  status.textContent = 'Checking live balances…';
  el('walletRows').replaceChildren();
  el('metrics').replaceChildren();
  try {
    const {asset,accounts} = await read('data/transparency-log.json');
    const query = 'assets?asset_code=OGC&asset_issuer=' + asset.issuer;
    el('assetSource').href = horizon + query;
    const [assets,bids,asks,ledger,...wallets] = await Promise.all([
      query,'offers?limit=200&buying=OGC:'+asset.issuer,'offers?limit=200&selling=OGC:'+asset.issuer,
      'ledgers?limit=1&order=desc', ...accounts.map(a => 'accounts/'+a.address)
    ].map(path => read(horizon+path)));
    const data = assets._embedded.records[0];
    const last = ledger._embedded.records[0];
    if (data.asset_issuer !== asset.issuer || data.asset_code !== 'OGC' ||
        !(Math.abs(Date.now()-Date.parse(last.closed_at)) < 300000)) throw Error('Stale ledger');
    const held = wallets.map(a => {
      const line = a.balances.find(b => b.asset_code==='OGC' && b.asset_issuer===asset.issuer);
      return line ? amount(line.balance) : 0n;
    });
    const known = held.reduce((x,y)=>x+y,0n);
    const trust = Object.values(data.balances).map(amount).reduce((x,y)=>x+y,0n);
    const claim = amount(data.claimable_balances_amount);
    const pool = amount(data.liquidity_pools_amount);
    const contracts = amount(data.contracts_amount);
    const total = trust+claim+pool+contracts;
    if (known>trust || !total) throw Error('Balances changed during read');
    const dist = held[accounts.findIndex(a=>a.role==='distribution')];
    const count = list => list._embedded.records.length===200 ? '200+' : list._embedded.records.length;
    const cards = [
      ['Outstanding OGC',show(total),'Includes '+show(trust)+' on trustlines'],
      ['Distribution share',Number(dist*1000000n/total)/10000+'%',show(dist)+' OGC in distribution'],
      ['Other trustline balances',show(trust-known),'OGC outside listed accounts'],
      ['Claimable OGC',show(claim),data.num_claimable_balances+' pending balances'],
      ['OGC in liquidity pools',show(pool),show(contracts)+' OGC in contracts'],
      ['Open offers',count(bids)+' buy · '+count(asks)+' sell',data.accounts.authorized+' authorized trustlines']
    ];
    for (const [label,value,detail] of cards) {
      const card = node('div','border rounded-xl bg-slate-50 p-5 min-w-0','');
      card.append(node('p','text-sm font-semibold text-gray-600',label),
        node('p','text-2xl font-bold text-primary my-2 break-words',value),
        node('p','text-sm text-gray-600 break-words',detail));
      el('metrics').append(card);
    }
    accounts.forEach(({role,address},i)=>{
      const row = node('div','grid sm:grid-cols-3 border-b gap-1 py-3','');
      const link = node('a','text-primary capitalize underline',role.replaceAll('_',' '));
      link.href='https://stellar.expert/explorer/public/account/'+address;
      row.append(link,node('span','font-semibold',role==='issuer'?'Issuing account':show(held[i])+' OGC'),
        node('span','text-gray-700',authority(wallets[i])));
      el('walletRows').append(row);
    });
    status.textContent = 'Ledger '+last.sequence+' · '+last.closed_at+' · Separate Horizon reads. Refresh for changes.';
  } catch {
    el('metrics').replaceChildren();
    el('walletRows').replaceChildren();
    status.textContent='Live data unavailable or inconsistent. Retry or check the source. The reporting log below is historical.';
  } finally { el('refreshLedger').disabled=false; }
}
el('refreshLedger').addEventListener('click',refresh);
refresh();
