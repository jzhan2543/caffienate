import { useState, useEffect, useCallback } from 'react'
import api from '../api/client'

export function usePrices(shopId) {
  const [prices, setPrices] = useState([])
  const [loading, setLoading] = useState(false)

  const fetchPrices = useCallback(async () => {
    if (!shopId) return
    setLoading(true)
    try {
      const { data } = await api.get(`/shops/${shopId}/prices`)
      setPrices(data)
    } catch (err) {
      console.error('Failed to fetch prices:', err)
    } finally {
      setLoading(false)
    }
  }, [shopId])

  useEffect(() => { fetchPrices() }, [fetchPrices])

  return { prices, loading, refetch: fetchPrices }
}
