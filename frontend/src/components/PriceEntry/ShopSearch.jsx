import { useState, useEffect } from 'react'
import api from '../../api/client'

export default function ShopSearch({ onSelect }) {
  const [query, setQuery] = useState('')
  const [results, setResults] = useState([])
  const [showDropdown, setShowDropdown] = useState(false)

  useEffect(() => {
    if (query.length < 2) { setResults([]); return }
    const timer = setTimeout(async () => {
      try {
        const { data } = await api.get(`/shops?q=${encodeURIComponent(query)}`)
        setResults(data)
        setShowDropdown(true)
      } catch { setResults([]) }
    }, 300)
    return () => clearTimeout(timer)
  }, [query])

  return (
    <div className="shop-search">
      <input
        type="text"
        placeholder="Search existing shops..."
        value={query}
        onChange={e => setQuery(e.target.value)}
        onFocus={() => results.length && setShowDropdown(true)}
        onBlur={() => setTimeout(() => setShowDropdown(false), 200)}
      />
      {showDropdown && results.length > 0 && (
        <ul className="search-dropdown">
          {results.map(shop => (
            <li key={shop.id} onMouseDown={() => { onSelect(shop); setQuery(shop.name); setShowDropdown(false) }}>
              {shop.name} — {shop.address}
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}
