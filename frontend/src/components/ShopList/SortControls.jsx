const OPTIONS = [
  { value: 'price_asc', label: 'Price (low to high)' },
  { value: 'price_desc', label: 'Price (high to low)' },
  { value: 'name', label: 'Name (A-Z)' },
  { value: 'date', label: 'Recently updated' }
]

export default function SortControls({ current, onChange }) {
  return (
    <div className="sort-controls">
      <label htmlFor="sort-select">Sort by: </label>
      <select id="sort-select" value={current} onChange={e => onChange(e.target.value)}>
        {OPTIONS.map(o => (
          <option key={o.value} value={o.value}>{o.label}</option>
        ))}
      </select>
    </div>
  )
}
