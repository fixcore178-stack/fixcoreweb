import {business, policies} from './site';
export const faqs = [
  { q: 'How do I get a quote?', a: 'Pick your device and problem in the quote builder, add the model and send the prepared message on WhatsApp. We will reply with what it needs and what it costs.' },
  { q: 'Do I need to message before bringing a device?', a: 'Yes. Message us first so we can confirm the repair and arrange drop-off at 3 Alice Street, Curepe.' },
  { q: 'My device got wet. What should I do?', a: 'Switch it off, do not try to charge it, and message us with the model and what happened.' },
  { q: 'Do you need a deposit?', a: policies.deposit },
  { q: 'Do you offer a warranty?', a: business.warranty || 'Message us to confirm the terms for your repair.' },
  { q: 'How do I pay?', a: policies.payment },
];

