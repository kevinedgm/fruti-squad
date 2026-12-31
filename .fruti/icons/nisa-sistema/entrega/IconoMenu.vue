<script setup>
import { computed } from 'vue'
import iconos from './iconos.json'

const props = defineProps({
  // Número de módulo ("6") o de sección ("6-3"), tal como está en data-modulo y data-seccion
  id: { type: [String, Number], required: true },
  // Carpeta pública donde se copió menu/sprite.svg
  sprite: { type: String, default: '/iconos/menu/sprite.svg' },
})

const icono = computed(() => {
  const id = String(props.id)
  return (iconos.modulos[id] || iconos.secciones[id])?.menu
})
</script>

<template>
  <svg v-if="icono" class="icono-menu" width="20" height="20" focusable="false" aria-hidden="true">
    <use :href="`${sprite}#nn-${icono}`" />
  </svg>
  <slot v-else />
</template>
