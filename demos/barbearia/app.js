(() => {
  const SERVICES = [
    { id: 'corte', name: 'Corte', min: 30, price: 45 },
    { id: 'barba', name: 'Barba', min: 30, price: 35 },
    { id: 'combo', name: 'Corte + Barba', min: 60, price: 70 },
    { id: 'pezinho', name: 'Pezinho', min: 15, price: 20 },
    { id: 'sobrancelha', name: 'Sobrancelha', min: 15, price: 15 },
    { id: 'infantil', name: 'Corte infantil', min: 30, price: 40 },
  ];
  const BARBERS = [
    { id: 'any', name: 'Sem preferência', role: 'Primeiro disponível', face: '★' },
    { id: 'rafa', name: 'Rafa', role: 'Cortes clássicos', face: 'R' },
    { id: 'duda', name: 'Duda', role: 'Degradê e navalhado', face: 'D' },
    { id: 'leo', name: 'Léo', role: 'Barba e acabamento', face: 'L' },
  ];
  const KEY = 'vila-navalha-agendamentos';
  const brl = (n) => n.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
  const esc = (s) => s.replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const byId = (list, id) => list.find((x) => x.id === id);
  const iso = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  const load = () => { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch { return []; } };
  const save = (list) => { try { localStorage.setItem(KEY, JSON.stringify(list)); } catch { /* sem armazenamento */ } };

  // Vitrine de serviços e equipe
  document.getElementById('menu').innerHTML = SERVICES.map((s) =>
    `<div class="item"><div><h3>${s.name}</h3><small>${s.min} min</small></div><span class="price">${brl(s.price)}</span></div>`).join('');
  document.getElementById('team').innerHTML = BARBERS.slice(1).map((b) =>
    `<div class="barber"><div class="face" aria-hidden="true">${b.face}</div><h3>${b.name}</h3><small>${b.role}</small></div>`).join('');

  // Próximos 7 dias de funcionamento (domingo fechado)
  const days = [];
  for (let d = new Date(), guard = 0; days.length < 7 && guard < 14; d.setDate(d.getDate() + 1), guard++) {
    if (d.getDay() !== 0) days.push(new Date(d));
  }
  const dayLabel = (d, i) => {
    const today = iso(new Date());
    const wd = iso(d) === today ? 'Hoje' : d.toLocaleDateString('pt-BR', { weekday: 'short' }).replace('.', '');
    return { wd, dm: d.toLocaleDateString('pt-BR', { day: '2-digit', month: '2-digit' }) };
  };
  const longDate = (s) => new Date(`${s}T12:00:00`).toLocaleDateString('pt-BR', { weekday: 'long', day: 'numeric', month: 'long' });

  // Horários: alguns já vêm ocupados para a demonstração parecer um dia real
  const hash = (str) => { let h = 7; for (const c of str) h = (h * 31 + c.charCodeAt(0)) >>> 0; return h; };
  const slotsFor = (date, barber) => {
    const d = new Date(`${date}T12:00:00`);
    const end = d.getDay() === 6 ? 17 : 19;
    const now = new Date();
    const mine = load();
    const out = [];
    for (let h = 9; h < end; h++) for (const m of ['00', '30']) {
      const t = `${String(h).padStart(2, '0')}:${m}`;
      const past = date === iso(now) && new Date(`${date}T${t}:00`) <= now;
      const busy = hash(`${date}|${barber}|${t}`) % 10 < 3;
      const booked = mine.some((b) => b.date === date && b.time === t && (b.barber === barber || barber === 'any' || b.barber === 'any'));
      out.push({ t, off: past || busy || booked });
    }
    return out;
  };

  const st = { step: 1, service: null, barber: null, date: null, time: null, name: '', phone: '', error: '', done: null };
  const wizard = document.getElementById('wizard');
  const summary = document.getElementById('summary');

  const canNext = () => (st.step === 1 && st.service) || (st.step === 2 && st.barber) || (st.step === 3 && st.date && st.time);

  const renderSummary = () => {
    const s = byId(SERVICES, st.service), b = byId(BARBERS, st.barber);
    const mine = load();
    summary.innerHTML = `<h3>Seu agendamento</h3>
      <dl><dt>Serviço</dt><dd>${s ? s.name : '—'}</dd><dt>Barbeiro</dt><dd>${b ? b.name : '—'}</dd>
      <dt>Dia</dt><dd>${st.date ? longDate(st.date) : '—'}</dd><dt>Horário</dt><dd>${st.time || '—'}</dd></dl>
      <div class="total"><span>Total</span><b>${s ? brl(s.price) : '—'}</b></div>
      ${mine.length ? `<div class="mine"><p class="sub">Seus horários neste aparelho</p><ul>${mine.map((m) =>
        `<li><span>${esc(byId(SERVICES, m.service).name)} · ${longDate(m.date)} · ${m.time}</span><button data-cancel="${m.code}">Cancelar</button></li>`).join('')}</ul></div>` : ''}`;
  };

  const render = () => {
    const bar = `<div class="stepbar" aria-hidden="true">${[1, 2, 3, 4].map((n) => `<i class="${n <= st.step ? 'on' : ''}"></i>`).join('')}</div>`;
    let body = '';
    if (st.done) {
      const d = st.done;
      body = `<div class="ticket"><div class="check" aria-hidden="true">✓</div><h3 class="q">Horário confirmado!</h3>
        <p>${esc(d.name)}, seu ${byId(SERVICES, d.service).name.toLowerCase()} está marcado para<br><strong>${longDate(d.date)}, às ${d.time}</strong> com ${byId(BARBERS, d.barber).name === 'Sem preferência' ? 'o primeiro barbeiro disponível' : byId(BARBERS, d.barber).name}.</p>
        <div class="code">${d.code}</div>
        <p class="note">Demonstração: nada foi enviado. Num site real, o cliente e a barbearia recebem a confirmação no WhatsApp.</p>
        <div class="navrow" style="justify-content:center"><button class="btn" data-act="again">Fazer outro agendamento</button></div></div>`;
      wizard.innerHTML = body; renderSummary(); return;
    }
    if (st.step === 1) {
      body = `<h3 class="q">1. Qual serviço?</h3><div class="opts">${SERVICES.map((s) =>
        `<button class="opt" data-set="service" data-val="${s.id}" aria-pressed="${st.service === s.id}"><span>${s.name} <small>· ${s.min} min</small></span><strong>${brl(s.price)}</strong></button>`).join('')}</div>`;
    } else if (st.step === 2) {
      body = `<h3 class="q">2. Com quem?</h3><div class="opts">${BARBERS.map((b) =>
        `<button class="opt" data-set="barber" data-val="${b.id}" aria-pressed="${st.barber === b.id}"><span>${b.name}</span><small>${b.role}</small></button>`).join('')}</div>`;
    } else if (st.step === 3) {
      body = `<h3 class="q">3. Quando?</h3><div class="opts cols">${days.map((d, i) => { const l = dayLabel(d, i);
        return `<button class="opt" data-set="date" data-val="${iso(d)}" aria-pressed="${st.date === iso(d)}"><span>${l.wd}</span><small>${l.dm}</small></button>`; }).join('')}</div>`;
      if (st.date) {
        const slots = slotsFor(st.date, st.barber);
        body += `<p class="sub">Horários disponíveis</p>${slots.some((s) => !s.off)
          ? `<div class="opts cols">${slots.map((s) => `<button class="opt" data-set="time" data-val="${s.t}" aria-pressed="${st.time === s.t}" ${s.off ? 'disabled' : ''}>${s.t}</button>`).join('')}</div>`
          : '<p class="note">Sem horários livres neste dia. Escolha outro.</p>'}`;
      }
    } else {
      body = `<h3 class="q">4. Seus dados</h3>
        <label class="field"><span>Seu nome</span><input id="f-name" autocomplete="name" value="${esc(st.name)}" maxlength="60"></label>
        <label class="field"><span>WhatsApp (com DDD)</span><input id="f-phone" inputmode="tel" autocomplete="tel" placeholder="(27) 99999-9999" value="${esc(st.phone)}" maxlength="16"></label>
        <p class="err" role="alert">${st.error}</p>
        <p class="note">Demonstração: os dados ficam só neste aparelho e não são enviados a ninguém.</p>`;
    }
    const next = st.step < 4
      ? `<button class="btn" data-act="next" ${canNext() ? '' : 'disabled'}>Continuar</button>`
      : '<button class="btn" data-act="confirm">Confirmar agendamento</button>';
    wizard.innerHTML = `${bar}${body}<div class="navrow">${st.step > 1 ? '<button class="btn line" data-act="back">Voltar</button>' : '<span></span>'}${next}</div>`;
    renderSummary();
  };

  const maskPhone = (v) => {
    const d = v.replace(/\D/g, '').slice(0, 11);
    if (d.length <= 2) return d.length ? `(${d}` : '';
    if (d.length <= 6) return `(${d.slice(0, 2)}) ${d.slice(2)}`;
    if (d.length <= 10) return `(${d.slice(0, 2)}) ${d.slice(2, 6)}-${d.slice(6)}`;
    return `(${d.slice(0, 2)}) ${d.slice(2, 7)}-${d.slice(7)}`;
  };

  wizard.addEventListener('input', (e) => {
    if (e.target.id === 'f-name') st.name = e.target.value;
    if (e.target.id === 'f-phone') { st.phone = maskPhone(e.target.value); e.target.value = st.phone; }
  });

  wizard.addEventListener('click', (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    if (b.dataset.set) {
      st[b.dataset.set] = b.dataset.val;
      if (b.dataset.set === 'date' || b.dataset.set === 'barber') st.time = null;
    } else if (b.dataset.act === 'next' && canNext()) { st.step++; }
    else if (b.dataset.act === 'back') { st.step--; st.error = ''; }
    else if (b.dataset.act === 'again') { Object.assign(st, { step: 1, service: null, barber: null, date: null, time: null, error: '', done: null }); }
    else if (b.dataset.act === 'confirm') {
      const name = st.name.trim(), digits = st.phone.replace(/\D/g, '');
      if (name.length < 2) st.error = 'Informe seu nome.';
      else if (digits.length < 10) st.error = 'Informe um WhatsApp com DDD.';
      else if (slotsFor(st.date, st.barber).find((s) => s.t === st.time).off) { st.error = 'Esse horário acabou de ser ocupado. Volte e escolha outro.'; }
      else {
        const code = `VN-${String(hash(st.date + st.time + name + Date.now())).slice(-4).padStart(4, '0')}`;
        const rec = { code, service: st.service, barber: st.barber, date: st.date, time: st.time };
        save([...load(), rec]);
        st.done = { ...rec, name }; st.error = '';
      }
    }
    render();
    if (b.dataset.act) document.getElementById('agendar').scrollIntoView({ block: 'start' });
  });

  summary.addEventListener('click', (e) => {
    const c = e.target.dataset.cancel;
    if (!c) return;
    save(load().filter((m) => m.code !== c));
    render();
  });

  // Limpa agendamentos de dias que já passaram
  save(load().filter((m) => m.date >= iso(new Date())));
  render();
})();
