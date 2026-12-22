// Import from the application where the scene reference is available.
export function inventory(root) {
  const rows = [];
  function visit(node, id) {
    rows.push({id, type:node.type, visible:node.visible,
      position:node.position?.toArray(), scale:node.scale?.toArray(),
      vertices:node.geometry?.attributes?.position?.count ?? 0});
    (node.children || []).forEach((child,i) =>
      visit(child, id + "/" + encodeURIComponent(child.name || child.type) + "#" + i));
  }
  visit(root,"root");
  return rows;
}

export async function frameTimes(count=120) {
  if (!Number.isInteger(count) || count<1 || count>10000) throw Error("Invalid frame count");
  const times=[];
  let previous;
  while (times.length<count) {
    const now=await new Promise(resolve=>requestAnimationFrame(resolve));
    if (document.hidden) throw Error("Keep the page visible");
    if (previous!==undefined) times.push(now-previous);
    previous=now;
  }
  return times;
}
