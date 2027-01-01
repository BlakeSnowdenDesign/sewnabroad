import wixData from 'wix-data';

// Notes from Kryss: links the plan embed to the "Plan Notes" collection.
$w.onReady(() => {
  const plan = $w('#html37');
  const sendNotes = async () => {
    const found = await wixData.query('PlanNotes').descending('_createdDate').limit(100).find();
    plan.postMessage({ type: 'notes', items: found.items.map(n => ({ name: n.title || '', note: n.description || '', date: new Date(n._createdDate).getTime() })) });
  };
  plan.onMessage(async event => {
    const m = event.data || {};
    if (m.type === 'ready') sendNotes().catch(console.error);
    if (m.type === 'note') {
      const title = String(m.name || '').trim().slice(0, 60);
      const description = String(m.note || '').trim().slice(0, 4000);
      try {
        if (!title || !description) throw new Error('empty note');
        await wixData.insert('PlanNotes', { title, description });
      } catch (err) {
        console.error(err);
        plan.postMessage({ type: 'failed' });
        return;
      }
      plan.postMessage({ type: 'saved' });
      sendNotes().catch(console.error);
    }
  });
});
