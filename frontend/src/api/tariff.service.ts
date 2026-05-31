import apiClient from './apiClient'
import type { Tariff } from '../types'

export const tariffService = {
  get(): Promise<{ data: Tariff }> {
    return apiClient.get('/tariff/')
  },

  update(pricePerHour: string): Promise<{ data: Tariff }> {
    return apiClient.put('/tariff/', { price_per_hour: pricePerHour })
  },
}
