import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '5s', target: 10 },   // warmup
    { duration: '10s', target: 100 }, // moderate load
    { duration: '10s', target: 300 }, // peak
    { duration: '5s', target: 0 },    // cooldown
  ],
  thresholds: {
    http_req_duration: ['p(95)<1000'], // 95% requests should be < 1000ms
  },
};

export default function () {
  // choose random item each iteration to spread load
  const items = ['A', 'B', 'C'];
  const item = items[Math.floor(Math.random() * items.length)];
  const payload = JSON.stringify({ item_id: item, quantity: 1 });
  const params = { headers: { 'Content-Type': 'application/json' } };

  // call checkout endpoint on the api service (Docker network)
  const res = http.post('http://api:8000/checkout', payload, params);

  check(res, {
    'status 200 or 400': (r) => r.status === 200 || r.status === 400,
  });

  sleep(0.1);
}
