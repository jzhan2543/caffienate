import { useState } from 'react'
import Layout from './components/Layout'
import ShopList from './components/ShopList/ShopList'
import PriceForm from './components/PriceEntry/PriceForm'
import { useShops } from './hooks/useShops'
import './App.css'

function App() {
  const { shops, loading, refetch } = useShops()
  const [showForm, setShowForm] = useState(false)

  return (
    <Layout>
      <div className="actions">
        <button className="add-btn" onClick={() => setShowForm(!showForm)}>
          {showForm ? 'Close' : '+ Add Price'}
        </button>
      </div>

      {showForm && (
        <PriceForm onSubmitted={() => { refetch(); setShowForm(false) }} />
      )}

      <ShopList shops={shops} loading={loading} />
    </Layout>
  )
}

export default App
