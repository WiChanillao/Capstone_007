const dias = ['dom', 'lun', 'mar', 'mie', 'jue', 'vie', 'sab'];
const reloj = new Intl.DateTimeFormat('en-US', {
  timeZone: 'America/Santiago', weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23',
});

// Los volúmenes existentes conservan este segundo turno en la nota del listado.
export function horarioPublicado({ horario, nota }) {
  if (nota?.includes('figura temporalmente cerrado')) return 'Temporalmente cerrado';
  if (horario === 'Lun a Dom: 09:00 - 19:00 hrs' && nota?.includes('Cierre del miércoles no calculado')) {
    return 'Jue a Mar: 09:00 - 19:00 hrs';
  }
  if (horario === 'Lun a Sáb: 09:00 - 13:00 hrs' && nota?.includes('El horario de la tarde (14:00-18:00)')) {
    return 'Lun a Sáb: 09:00 - 13:00 y 14:00 - 18:00 hrs';
  }
  return horario;
}

export function estaAbiertoAhora({ horario, nota = '' }, fecha = new Date()) {
  if (horario === 'Temporalmente cerrado') return false;
  const { weekday, hour, minute } = Object.fromEntries(reloj.formatToParts(fecha).map(p => [p.type, p.value]));
  const dia = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(weekday);
  const minutos = Number(hour) * 60 + Number(minute);
  const texto = (horario || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  let abierto = false;
  for (const grupo of texto.split(';')) {
    const rango = grupo.trim().match(/^([a-z]+)(?:\s+a\s+([a-z]+))?\s*:\s*(.+)$/);
    if (!rango) return null;
    const desde = dias.indexOf(rango[1]);
    const hasta = dias.indexOf(rango[2] || rango[1]);
    if (desde < 0 || hasta < 0) return null;
    const aplica = (dia - desde + 7) % 7 <= (hasta - desde + 7) % 7;
    for (const bloque of rango[3].replace(/\s*hrs\b/g, '').split(/\s+y\s+|,/)) {
      const horas = bloque.trim().match(/^([01]?\d|2[0-3]):([0-5]\d)\s*-\s*([01]?\d|2[0-3]):([0-5]\d)$/);
      if (!horas) return null;
      const inicio = Number(horas[1]) * 60 + Number(horas[2]);
      const fin = Number(horas[3]) * 60 + Number(horas[4]);
      if (fin < inicio) return null;
      if (aplica && minutos >= inicio && minutos <= fin) abierto = true;
      if (aplica && minutos > fin && nota.includes('Bloque de tarde no calculado')) return null;
    }
  }
  if (!abierto && [5, 6].includes(dia) && nota.includes('Bloques de viernes y sábado no calculados')) return null;
  if (!abierto && [0, 6].includes(dia) && nota.includes('Horario de fin de semana no calculado')) return null;
  if (!abierto && dia === 6 && nota.includes('Horario de sábado no calculado')) return null;
  return abierto;
}
