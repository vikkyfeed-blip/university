export interface Tariff {
  id: number
  price_per_hour: string
}

export interface ParkingSession {
  id: number
  car_number: string
  owner_name: string
  started_at: string
  ended_at: string | null
  total_cost: string | null
}
