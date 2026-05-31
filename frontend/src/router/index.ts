import { createRouter, createWebHistory } from 'vue-router'
import SessionsView from '../views/SessionsView.vue'
import StartParkingView from '../views/StartParkingView.vue'
import TariffView from '../views/TariffView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    { path: '/', component: SessionsView },
    { path: '/start', component: StartParkingView },
    { path: '/tariff', component: TariffView },
  ],
})

export default router
