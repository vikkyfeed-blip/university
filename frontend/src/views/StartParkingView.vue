<template>
  <DefaultLayout>
    <h2>Начать парковку</h2>

    <form class="form" @submit.prevent="submit">
      <InputText v-model="carNumber" placeholder="Номер машины" required />
      <InputText v-model="ownerName" placeholder="Имя владельца" required />
      <Button type="submit" label="Начать" />
    </form>
  </DefaultLayout>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import InputText from 'primevue/inputtext'
import Button from 'primevue/button'
import DefaultLayout from '../components/DefaultLayout.vue'
import { useParkingStore } from '../stores/parking'

const store = useParkingStore()
const router = useRouter()

const carNumber = ref('')
const ownerName = ref('')

async function submit() {
  await store.startSession(carNumber.value, ownerName.value)
  router.push('/')
}
</script>

<style scoped>
.form {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  max-width: 400px;
}
</style>
