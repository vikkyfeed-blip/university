<template>
  <DefaultLayout>
    <h2>Парковочные сессии</h2>

    <DataTable :value="store.sessions" striped-rows>
      <Column field="car_number" header="Номер машины" />
      <Column field="owner_name" header="Владелец" />
      <Column header="Начало">
        <template #body="{ data }">{{ formatDate(data.started_at) }}</template>
      </Column>
      <Column header="Конец">
        <template #body="{ data }">{{ data.ended_at ? formatDate(data.ended_at) : '—' }}</template>
      </Column>
      <Column header="Стоимость">
        <template #body="{ data }">{{ data.total_cost ? data.total_cost + ' ₽' : '—' }}</template>
      </Column>
      <Column>
        <template #body="{ data }">
          <Button v-if="!data.ended_at" label="Завершить" size="small" @click="store.endSession(data.id)" />
        </template>
      </Column>
    </DataTable>
  </DefaultLayout>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import DataTable from 'primevue/datatable'
import Column from 'primevue/column'
import Button from 'primevue/button'
import DefaultLayout from '../components/DefaultLayout.vue'
import { useParkingStore } from '../stores/parking'

const store = useParkingStore()

onMounted(() => store.fetchSessions())

function formatDate(dateStr: string) {
  return new Date(dateStr).toLocaleString('ru-RU')
}
</script>
