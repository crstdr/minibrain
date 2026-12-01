import { app } from './state.js';

export const LINK_LIMIT = 25;
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
export function isUuid(id) { return typeof id === 'string' && UUID.test(id); }
export function pairKey(observer, target) { return observer.toUpperCase() + ':' + target.toUpperCase(); }
export function isDemo() { return app.demo || app.graph?.demo; }

export function oversightLink(ops) {
  if (isDemo() || !Array.isArray(ops) || !ops.length || ops.length > LINK_LIMIT) return null;
  const pairs = new Map();
  for (const op of ops) {
    const { action, observer, target } = op || {};
    if ((action !== 'link' && action !== 'unlink') || !isUuid(observer) || !isUuid(target) ||
        observer.toUpperCase() === target.toUpperCase()) return null;
    const key = pairKey(observer, target);
    if (pairs.has(key) && pairs.get(key) !== action) return null;
    pairs.set(key, action);
  }
  return 'repoprompt-ce://agent/oversight?' + Array.from(pairs, ([key, action]) => 'op=' + action + ':' + key).join('&');
}

export function livePairs() {
  return new Set(app.graph.links.flatMap(({o, t}) => isUuid(o) && isUuid(t) ? [pairKey(o, t)] : []));
}

export function reconcileLinkEdit() {
  const edit = app.ui.linkEdit;
  if (!edit) return;
  if (isDemo()) { app.ui.linkEdit = null; return; }
  if (!app.model.byId.has(edit.observerId)) edit.observerId = null;
  const live = livePairs();
  const hadChanges = edit.ops.size > 0;
  for (const [key, {action}] of edit.ops) {
    if (live.has(key) === (action === 'link')) edit.ops.delete(key);
  }
  if (edit.applied && hadChanges && !edit.ops.size) app.ui.linkEdit = null;
}
