<template>
  <DefaultLayout>
    <h2>Тариф</h2>

    <p v-if="store.tariff">Текущая цена: <strong>{{ store.tariff.price_per_hour }} ₽/час</strong></p>
    <p v-else>Тариф не задан</p>

    <form class="form" @submit.prevent="submit">
      <InputText v-model="price" type="number" step="0.01" min="0" placeholder="Цена за час" required />
      <Button type="submit" label="Сохранить" />
    </form>
  </DefaultLayout>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import InputText from 'primevue/inputtext'
import Button from 'primevue/button'
import DefaultLayout from '../components/DefaultLayout.vue'
import { useParkingStore } from '../stores/parking'

const store = useParkingStore()
const price = ref('')

onMounted(async () => {
  await store.fetchTariff()
  if (store.tariff) price.value = store.tariff.price_per_hour
})

async function submit() {
  await store.updateTariff(price.value)
}
</script>

<style scoped>
.form {
  display: flex;
  gap: 0.5rem;
  max-width: 400px;
  margin-top: 1rem;
}
</style>
