(() => {
  const contoh = document.querySelector('.contoh-r2')
  const dialog = document.querySelector('#desktop')
  const buka = document.querySelector('.full')
  const aksi = document.querySelector('#aksi-demo')
  if (!contoh || !dialog || !buka || !aksi) return

  const pilihan = new Set(Array.from(aksi.options, opsi => opsi.value))
  const tombol = contoh.querySelectorAll('[data-kartu]')
  if (![...tombol].every(item => pilihan.has(item.dataset.kartu))) return

  for (const item of tombol) {
    item.addEventListener('click', () => {
      item.focus({preventScroll: true})
      buka.click()
      if (dialog.getAttribute('aria-modal') !== 'true') return
      aksi.value = item.dataset.kartu
      aksi.dispatchEvent(new Event('change', {bubbles: true}))
    })
  }
  contoh.hidden = false
})()
