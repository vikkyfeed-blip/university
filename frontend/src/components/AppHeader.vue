<template>
  <header class="header">
    <Button as="router-link" to="/" label="Сессии" link />
    <Button as="router-link" to="/start" label="Начать парковку" link />
    <Button as="router-link" to="/tariff" label="Тариф" link />
  </header>
</template>

<script setup lang="ts">
import Button from 'primevue/button'
</script>

<style scoped>
.header {
  padding: 1rem 2rem;
  border-bottom: 1px solid #e2e8f0;
  display: flex;
  gap: 0.5rem;
}
</style>
