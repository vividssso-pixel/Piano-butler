// Made-up students only. Term dates are STUDIO_DEFAULT's; holidays include Easter (26, 27, 29 Mar 2027).
const row = (id, name, o = {}, extra = {}) => ({ id, user_id: 'u1', name, grade: '', track: 'general', exam_date: null, plan_months: 3, lesson_dur: o.dur || 45,
  lesson_day: o.day || 'Monday', lesson_time: o.time || '16:00', lesson_day2: o.day2 || null, lesson_time2: o.time2 || null, start_phase: 'foundation', created_at: '2026-11-01T00:00:00Z',
  extra: JSON.stringify({ startDate: '2026-11-01', fee: 50, payBy: 'transfer', lessonsPerWeek: 1, ...extra }) });
function db() {
  return {
    students: [
      row('s1', 'Mia R', { day: 'Monday', time: '15:30', dur: 30 }, { fee: 40 }),
      row('s2', 'Mia T', { day: 'Monday', time: '16:00', dur: 45 }, { fee: 60 }),
      row('s3', 'Leo Sample', { day: 'Tuesday', time: '17:00', dur: 30 }, { fee: 45, gstMode: 'add' }),
      row('s4', 'Ava Sample', { day: 'Wednesday', time: '16:30', dur: 60 }, { fee: 80 }),
      row('s5', 'Noah Sample', { day: 'Monday', time: '17:00', dur: 30 }, { fee: 45, notConfirmed: true }),
      row('s6', 'Zoe Sample', {}, { noSlot: true, fee: 50 }),
      row('s7', 'Ivy Sample', { day: 'Friday', time: '16:00', dur: 30 }, { fee: 40 }),
    ],
    lesson_logs: [], lesson_overrides: [], student_links: [], lesson_requests: [], lesson_sessions: [],
  };
}
const studio = { business: 'Sample Studio', bsb: '000-000', account: '12345678', bankName: 'Sample Bank' };
module.exports = { db, studio };
