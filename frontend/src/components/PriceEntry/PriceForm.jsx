import { useState } from 'react'
import api from '../../api/client'
import ShopSearch from './ShopSearch'

export default function PriceForm({ onSubmitted }) {
  const [mode, setMode] = useState('existing') // 'existing' | 'new'
  const [selectedShop, setSelectedShop] = useState(null)
  const [newShop, setNewShop] = useState({ name: '', address: '', lat: 0, lng: 0 })
  const [price, setPrice] = useState('')
  const [submitting, setSubmitting] = useState(false)
  const [error, setError] = useState(null)

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError(null)
    setSubmitting(true)

    try {
      let shopId = selectedShop?.id

      if (mode === 'new') {
        if (!newShop.name) { setError('Shop name is required'); setSubmitting(false); return }
        const { data: created } = await api.post('/shops', newShop)
        shopId = created.id
      }

      if (!shopId) { setError('Please select or create a shop'); setSubmitting(false); return }
      if (!price || parseFloat(price) <= 0) { setError('Enter a valid price'); setSubmitting(false); return }

      await api.post(`/shops/${shopId}/prices`, { price: parseFloat(price) })
      setPrice('')
      setSelectedShop(null)
      setNewShop({ name: '', address: '', lat: 0, lng: 0 })
      onSubmitted?.()
    } catch (err) {
      setError(err.response?.data?.error || err.message)
    } finally {
      setSubmitting(false)
    }
  }

  return (
    <form className="price-form" onSubmit={handleSubmit}>
      <h2>Add a Price</h2>

      <div className="mode-toggle">
        <button type="button" className={mode === 'existing' ? 'active' : ''} onClick={() => setMode('existing')}>
          Existing Shop
        </button>
        <button type="button" className={mode === 'new' ? 'active' : ''} onClick={() => setMode('new')}>
          New Shop
        </button>
      </div>

      {mode === 'existing' ? (
        <ShopSearch onSelect={setSelectedShop} />
      ) : (
        <div className="new-shop-fields">
          <input placeholder="Shop name" value={newShop.name} onChange={e => setNewShop(s => ({ ...s, name: e.target.value }))} />
          <input placeholder="Address" value={newShop.address} onChange={e => setNewShop(s => ({ ...s, address: e.target.value }))} />
          <div className="coords">
            <input type="number" step="any" placeholder="Lat" value={newShop.lat || ''} onChange={e => setNewShop(s => ({ ...s, lat: parseFloat(e.target.value) || 0 }))} />
            <input type="number" step="any" placeholder="Lng" value={newShop.lng || ''} onChange={e => setNewShop(s => ({ ...s, lng: parseFloat(e.target.value) || 0 }))} />
          </div>
        </div>
      )}

      <div className="price-input">
        <label htmlFor="price">Flat White Price ($)</label>
        <input id="price" type="number" step="0.1" min="0" max="50" placeholder="5.00" value={price} onChange={e => setPrice(e.target.value)} />
      </div>

      {error && <p className="form-error">{error}</p>}
      <button type="submit" disabled={submitting}>{submitting ? 'Saving...' : 'Save Price'}</button>
    </form>
  )
}
