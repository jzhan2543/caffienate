import { useState } from 'react'
import ShopRow from './ShopRow'
import SortControls from './SortControls'

const SORT_FNS = {
  price_asc: (a, b) => (a.latest_price?.price ?? 0) - (b.latest_price?.price ?? 0),
  price_desc: (a, b) => (b.latest_price?.price ?? 0) - (a.latest_price?.price ?? 0),
  name: (a, b) => a.name.localeCompare(b.name),
  date: (a, b) => (b.latest_price?.date ?? '').localeCompare(a.latest_price?.date ?? '')
}

export default function ShopList({ shops, loading, onSelectShop }) {
  const [sort, setSort] = useState('price_asc')

  if (loading) return <p className="loading">Loading shops...</p>
  if (!shops.length) return <p className="empty">No shops yet. Add one above!</p>

  const sorted = [...shops].sort(SORT_FNS[sort])

  return (
    <div className="shop-list">
      <SortControls current={sort} onChange={setSort} />
      <table>
        <thead>
          <tr>
            <th>Shop</th>
            <th>Address</th>
            <th>Flat White</th>
            <th>Last Updated</th>
          </tr>
        </thead>
        <tbody>
          {sorted.map(shop => (
            <ShopRow key={shop.id} shop={shop} onClick={() => onSelectShop?.(shop)} />
          ))}
        </tbody>
      </table>
    </div>
  )
}
