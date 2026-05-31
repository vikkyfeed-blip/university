import { ref } from 'vue'
import { defineStore } from 'pinia'
import type { ParkingSession, Tariff } from '../types'
import { sessionsService } from '../api/sessions.service'
import { tariffService } from '../api/tariff.service'

export const useParkingStore = defineStore('parking', () => {
  const sessions = ref<ParkingSession[]>([])
  const tariff = ref<Tariff | null>(null)

  async function fetchSessions() {
    const response = await sessionsService.getAll()
    sessions.value = response.data
  }

  async function startSession(carNumber: string, ownerName: string) {
    const response = await sessionsService.start(carNumber, ownerName)
    sessions.value.unshift(response.data)
  }

  async function endSession(id: number) {
    const response = await sessionsService.end(id)
    const index = sessions.value.findIndex((s) => s.id === id)
    if (index !== -1) sessions.value[index] = response.data
  }

  async function fetchTariff() {
    const response = await tariffService.get()
    tariff.value = response.data
  }

  async function updateTariff(pricePerHour: string) {
    const response = await tariffService.update(pricePerHour)
    tariff.value = response.data
  }

  return { sessions, tariff, fetchSessions, startSession, endSession, fetchTariff, updateTariff }
})
