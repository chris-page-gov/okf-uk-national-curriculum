export const facetNames = {
  subject: 'Subject', stage: 'Key stage', year: 'Year group',
  type: 'Record type', status: 'Source status', tier: 'Pupil tier'
};

export const human = text => text.replace(/([a-z])([A-Z])/g, '$1 $2');
export const facet = (row, key) => key === 'type' ? row[6] : row[3][key] || ['Unspecified'];
export const family = row => [human(row[2]), ...(row[3].subject || []), ...(row[3].stage || [])].join(' · ');

export function recordFilter(params) {
  const words = (params.get('q') || '').toLocaleLowerCase('en-GB').trim().split(/\s+/).filter(Boolean);
  const active = Object.keys(facetNames).filter(key => params.getAll(key).some(Boolean));
  return row => {
    const text = [row[0], row[1], row[5], family(row)].join(' ').toLocaleLowerCase('en-GB');
    return words.every(word => text.includes(word)) &&
      active.every(key => params.getAll(key).some(value => facet(row, key).includes(value)));
  };
}
