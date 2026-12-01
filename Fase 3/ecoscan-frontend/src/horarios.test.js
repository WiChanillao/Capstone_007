import { describe, expect, it } from 'vitest';
import { estaAbiertoAhora, horarioPublicado } from './horarios.js';

describe('horarios de puntos limpios en Santiago', () => {
  const punto = {
    horario: 'Lun a Sáb: 09:00 - 13:00 hrs',
    nota: 'El horario de la tarde (14:00-18:00) no se calcula en la app; ver texto original.',
  };
  const horario = horarioPublicado(punto);
  it.each([['12:00', true], ['13:30', false], ['14:00', true], ['18:01', false]])(
    'martes a las %s', (hora, esperado) => {
      expect(estaAbiertoAhora({ horario }, new Date(`2026-12-01T${hora}:00-03:00`))).toBe(esperado);
    },
  );
  it('admite distintos turnos por día y un rango que cruza el domingo', () => {
    const horario = 'Sáb a Lun: 09:00 - 13:00; Mar: 15:00 - 18:00';
    expect(estaAbiertoAhora({ horario }, new Date('2026-11-29T11:00:00-03:00'))).toBe(true);
    expect(estaAbiertoAhora({ horario }, new Date('2026-12-01T11:00:00-03:00'))).toBe(false);
  });
  it('no afirma cierre si falta el turno de la tarde', () => {
    expect(estaAbiertoAhora({ horario: punto.horario, nota: 'Bloque de tarde no calculado en la app.' },
      new Date('2026-12-01T16:00:00-03:00'))).toBeNull();
  });
  it('respeta el cierre semanal indicado en la nota de 4R', () => {
    const horario = horarioPublicado({ horario: 'Lun a Dom: 09:00 - 19:00 hrs', nota: 'Cierre del miércoles no calculado en la app.' });
    expect(estaAbiertoAhora({ horario }, new Date('2026-12-02T11:00:00-03:00'))).toBe(false);
    expect(estaAbiertoAhora({ horario }, new Date('2026-12-03T11:00:00-03:00'))).toBe(true);
  });
  it('distingue cierre temporal de horario desconocido', () => {
    const horario = horarioPublicado({ horario: null, nota: 'figura temporalmente cerrado.' });
    expect(estaAbiertoAhora({ horario })).toBe(false);
    expect(estaAbiertoAhora({ horario: null })).toBeNull();
  });
  it.each(['Horario de sábado no calculado', 'Horario de fin de semana no calculado'])(
    'evita presentar un turno desconocido como cerrado: %s', nota => {
      expect(estaAbiertoAhora({ horario: 'Lun a Vie: 09:00 - 18:00 hrs', nota },
        new Date('2026-12-05T11:00:00-03:00'))).toBeNull();
    },
  );
});
