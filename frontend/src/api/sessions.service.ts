import apiClient from './apiClient'
import type { ParkingSession } from '../types'

export const sessionsService = {
  getAll(): Promise<{ data: ParkingSession[] }> {
    return apiClient.get('/sessions/')
  },

  start(carNumber: string, ownerName: string): Promise<{ data: ParkingSession }> {
    return apiClient.post('/sessions/', { car_number: carNumber, owner_name: ownerName })
  },

  end(id: number): Promise<{ data: ParkingSession }> {
    return apiClient.post(`/sessions/${id}/end/`)
  },
}
