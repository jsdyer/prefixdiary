export const fields = ["Status","Pooled","Exchange","Province","Company","OCN","Date assigned","Remarks"];
export function phoneParts(value) {
  const text = value.trim();
  if (!/^(?:\+?1[ .()-]*)?[0-9(][0-9 ().-]*$/.test(text)) return null;
  let digits = text.replace(/\D/g, "");
  if ((digits.length === 11 || text.startsWith("+1")) && digits.startsWith("1")) digits = digits.slice(1);
  if (!/^[2-9]\d{2}[2-9]\d{2}(?:\d|\d{4})?$/.test(digits)) return null;
  const prefix = digits.slice(0,3) + "-" + digits.slice(3,6);
  return {prefix, block: digits.length > 6 ? prefix + "-" + digits[6] : null};
}

// Match published exchange names first. A substring like Halifax in
// St-Ferdinand-D'Halifax belongs to a different exchange and province.
const fold = text => text.normalize('NFKD').replace(/\p{M}/gu,'')
  .toLowerCase().replace(/[’‘]/g,"'").replace(/[.,]/g,' ').trim().replace(/\s+/g,' ');
const cities = new WeakMap();
function exchange(attrs) {
  if (!cities.has(attrs)) {
    const name=fold(attrs[2]||'');
    cities.set(attrs, [name, (name+' '+(attrs[3]||'').toLowerCase()).trim()]);
  }
  return cities.get(attrs);
}

export function searchScope(rows, query) {
  const prefix = phoneParts(query)?.prefix;
  if (prefix) return {prefix};
  const term = fold(query);
  const exact = Boolean(term && rows.some(([,attrs])=>attrs[2] && exchange(attrs).includes(term)));
  return {term, exact};
}

export function selectRows(rows,area,status,query,saved,scope=searchScope(rows,query)) {
  const plain=query.trim().toLowerCase();
  return rows.filter(([key,attrs])=>{
    if ((area && !key.startsWith(area+"-")) || (status && attrs[0]!==status) || (saved && !saved.has(key))) return false;
    if (scope.prefix) return key===scope.prefix;
    if (scope.exact) return Boolean(attrs[2] && exchange(attrs).includes(scope.term));
    return !plain || (scope.term && exchange(attrs)[1].includes(scope.term)) ||
      [key,...attrs].join(" ").toLowerCase().includes(plain);
  });
}
export function changedFields(before,after) {
  if (!before) return "First listed · "+after[0];
  if (!after) return "Removed from the edition";
  return fields.flatMap((label,i)=>before[i]===after[i]?[]:[label+" "+(before[i]||"—")+" → "+(after[i]||"—")]).join(" · ");
}
