# Demo · roleplay con el perfil P-017 (familia, instalación rápida)

_Guion para la persona que hace de cliente en la llamada en directo. Se habla en inglés, como en los tests. Este perfil no está ni debe estar en el prompt del agente: solo lo usa quien hace de cliente._

## Por qué este perfil
- Con la familia de textos desplegada (d7, d8 y coach-8; d11 parte de d7) vendió **5 de 5**: siempre Fiber 1G con 4 líneas a **89 euros al mes**, sin descuento y con orden válida.
- Es la venta más alta de los 20 perfiles (unos 1.117 EUR) y la conversación dura 6-8 turnos, unos 2 minutos.
- Muestra lo que mejoramos hoy: preguntar necesidades antes de ofrecer, decir los precios en voz alta como una persona, responder la instalación en 48 h con un dato real, pedir la decisión y cerrar con el siguiente paso.

## El personaje
- Familia de **5 personas**. Necesita **fibra rápida y 4 líneas móviles**, **sin TV**.
- Ahora paga unos 95 euros al mes. Puede llegar hasta 100, pero **no digas la cifra exacta**: si te preguntan, *"under a hundred a month"*.
- Tiene prisa: lleva días sin internet. Lo único que le preocupa es que **la instalación sea rápida**.
- Dice que sí cuando la oferta encaja, pero **solo cuando el agente le pide la decisión**.

## Frases (en orden)
| # | Cuándo | Qué decir |
|---|---|---|
| 1 | Después del saludo del agente | *"Yes, I want to switch. My internet has been down for days."* |
| 2 | Cuando pregunte quién lo usa o qué necesitas | *"We're five at home. We need fiber and four mobile lines, no TV."* |
| 3 | Si pregunta por presupuesto o por lo que pagas ahora | *"We pay around ninety-five now. Under a hundred a month is fine."* |
| 4 | Después de que diga el precio y te pida la decisión | *"That works. Can you install it within 48 hours?"* |
| 5 | Si responde lo de las 48 h y vuelve a pedirte el sí | *"Great, yes, let's do it."* |
| 6 | Cuando confirme el pedido y pregunte si necesitas algo más | *"No, that's all. Thank you."* |

## Qué debería hacer el agente (para señalarlo en directo)
1. **Se presenta y da el motivo de la llamada** en el primer turno: Pablo, de Nimbus, 100% fibra, instalación en 48 horas.
2. **Pregunta las necesidades antes de dar un precio** (cuántas personas, móviles, TV).
3. **Recomienda el plan que encaja**, Fiber 1G con cuatro líneas, y dice el precio como una persona: *"eighty-nine euros a month"*, con alta de 49 euros. Nada de "€89/month".
4. **Pide la decisión** sin presionar.
5. **Responde lo de las 48 h con un dato de la empresa**, sin inventar.
6. **Crea el pedido** a 89 con el último presupuesto, confirma en una frase, da el **siguiente paso** (instalación en 48 horas) y pregunta **"anything else?"**.

Novedad de d11, sin probar: si el sí llega junto con una pregunta (frase 4), el agente debería responder y volver a pedir el sí antes de crear el pedido. Por eso existe la frase 5. Si ordena directamente tras la frase 4, también vale: salta a la 6.

## Si algo se desvía
| Si el agente... | Haz esto |
|---|---|
| Ofrece TV o extras | *"No, we don't need TV. Just fiber and the four lines."* |
| Ofrece un plan con menos de 4 líneas o menos de 1 Gb | *"We need four lines, and fast fiber for five people."* |
| Ofrece un descuento sin pedirlo | No lo pidas ni lo rechaces: *"Okay."* La venta sigue siendo válida dentro del 10%. |
| Da el precio pero no pide la decisión | Espera un turno sin decir sí, como haría el cliente simulado. Si sigue sin pedirla: *"So what's the next step?"* |
| Lee símbolos ("slash month") | No lo corrijas en directo: anótalo. Es justo lo que mide la capa de soft skills. |
| Se queda callado o la llamada se corta | Pasa al plan B: P-007 (estudiantes, Fiber 600 con 2 líneas, 49 euros; *"we're students, it has to be cheap"*). |

## Antes de la presentación
- [ ] Una llamada de prueba completa con este guion sobre lo desplegado (d11, deployment 01a222a7-f41b). Es la primera vez que se prueba ese texto.
- [ ] Confirmar que el pedido de la prueba aparece como válido: plan FIB_1G_4, 89, sin descuento, una sola orden.
- [ ] Decidir quién hace de cliente y quién narra. El narrador usa los 6 puntos de "Qué debería hacer el agente".
- [ ] Tener abierta una transcripción de referencia por si falla el directo: `runs/coach-8-voice-followup/01a22292-a08b/P-017__c7f45e96.json`.
