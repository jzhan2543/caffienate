import { useState, useEffect, useCallback } from 'react'
import api from '../api/client'

export function useShops() {
  const [shops, setShops] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const fetchShops = useCallback(async () => {
    setLoading(true)
    try {
      const { data } = await api.get('/prices/latest')
      setShops(data)
      setError(null)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => { fetchShops() }, [fetchShops])

  return { shops, loading, error, refetch: fetchShops }
}
