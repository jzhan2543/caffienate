import { formatPrice, formatDate } from '../../utils/format'

export default function ShopRow({ shop, onClick }) {
  const price = shop.latest_price

  return (
    <tr className="shop-row" onClick={onClick} style={{ cursor: 'pointer' }}>
      <td className="shop-name">{shop.name}</td>
      <td className="shop-address">{shop.address}</td>
      <td className="shop-price">{price ? formatPrice(price.price, price.currency) : '-'}</td>
      <td className="shop-date">{price ? formatDate(price.date) : '-'}</td>
    </tr>
  )
}
