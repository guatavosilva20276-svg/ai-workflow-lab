#!/usr/bin/env python3
import os, html, json
from PIL import Image, ImageDraw, ImageFont
BASE=os.path.expanduser("~/workspace/proactivity/2026-12-27-site-ia-eua/ai-workflow-lab")
SITE="https://ai-workflow-lab-smoky.vercel.app"
os.makedirs(BASE+"/articles",exist_ok=True)

ARTICLES=[
 dict(slug="ai-follow-up-declined-repairs-auto-shops",cat="Auto Repair",emoji="🔧",mins=6,date_short="Dec 30, 2026",date_long="December 30, 2026",related=["ai-estimate-follow-up-contractors","ai-invoice-reminders-late-payments-small-business","ai-review-replies-small-business-google"],
 title="How Auto Repair Shops Can Use AI to Follow Up on Declined Repairs",
 desc="A calm, three-message follow-up system for declined repairs: what to record at the counter, the exact copy, and where AI helps without inventing a diagnosis.",
 intro="Every repair shop has the same quiet pile: inspections where the customer said 'not today' to brakes, tires, a battery or a leak, then drove away. Some of those cars come back when the problem gets louder. Many go to whichever shop the customer happens to call that day. The work was already diagnosed and already quoted by you — what is missing is a polite reminder at the right moment. AI can write those reminders in seconds, but only if the facts come from your inspection sheet, never from the model.",
 sections=[("Step 1: Record the decline like you will need it later","At the counter, save five things for every declined item: customer name and best contact, vehicle, the exact repair declined, the quoted price and date, and how urgent your technician rated it — safety now, soon, or watch it. Add one plain-English line the customer actually heard, such as 'front pads at 3mm' in your own words from the inspection. This record is the whole system. If the note only says 'declined work', AI will fill the gap with generic warnings that sound like a scare tactic, and the customer will smell it. Keep the list in your shop software or a simple spreadsheet, and mark anyone who asked not to be contacted so they never enter the sequence."),
 ("Step 2: Sort by urgency, not by price","Safety items get one reminder within a few days, while the inspection is still fresh. 'Soon' items get a reminder in a few weeks. 'Watch it' items wait for the next service visit or a seasonal check-in. Sorting this way protects trust: a customer who hears from you once about worn brakes reads it as care, while a customer who gets three messages about a cabin filter reads it as a sales push. It also protects your schedule, because the follow-ups that land are the jobs you actually want in the bay. Feed AI one group at a time with the real vehicle, repair and quote date, and ask for drafts under 50 words."),
 ("Step 3: The three messages (copy you can adapt)","Message one, a few days after the visit, for safety items: 'Hi {name}, it's {advisor} at {shop}. When your {vehicle} was in on {date}, we noted {repair} and quoted {price}. No pressure, but that one is worth doing soon — want me to check a time this week?' Message two, a few weeks later, adds something useful instead of repeating the pitch: 'Quick note on the {vehicle}: if you notice {symptom the customer would feel}, that is usually the {repair} we flagged. We can recheck it free while you wait' — only promise a free recheck if your shop truly offers one. Message three closes the loop: 'Last note from me, {name} — should I keep the {repair} on file for your next visit, or have you had it done elsewhere?' A clear answer either way cleans your list and keeps the door open."),
 ("Step 4: Let AI draft, let the advisor send","AI is good at turning your spreadsheet rows into personal drafts and at softening a message that reads too blunt. It is not allowed to change the diagnosis, the price, the urgency or the symptoms. Read every draft against the inspection sheet and delete anything added: a discount you never approved, a deadline that does not exist, or a warning stronger than what your technician wrote. Send from the number or email customers already know, during business hours, in small batches so replies get answered the same day. The moment someone replies — yes, no, or already fixed — stop the sequence for that repair and update the record."),
 ("Step 5: Measure booked bays, not sent texts","Track four numbers each month: declined repairs recorded, reminders sent, replies, and jobs booked from follow-up. If replies are high but bookings are low, the friction is probably scheduling or price shock, so offer two concrete times and restate the quote clearly. If nobody replies, check whether the first message sounds like care or like a coupon. Then fix the leak upstream: the best follow-up list is a short one, because the advisor explained the 'why' well at the counter and booked the safety work before the car left. Follow-up rescues the rest — it should never have to rescue everything.")],
 prompt="You are drafting declined-repair follow-up messages for an auto repair shop. For each row I paste (customer name, vehicle, repair declined, quoted price, visit date, urgency: safety/soon/watch, message stage 1, 2 or 3), write one message under 50 words: identify the shop, name the vehicle and repair, end with one easy question. Never change the price, diagnosis or urgency, never invent symptoms, discounts or deadlines. Flag any row with missing data instead of guessing.",
 mistake="Sending every declined customer the same discount blast a month later. It trains people to decline and wait for the coupon, and it buries the one safety item that genuinely needed a prompt, personal reminder. Sort by urgency, quote your own inspection, and earn the booking with care first."),
 dict(slug="ai-invoice-reminders-late-payments-small-business",cat="Getting Paid",emoji="🧾",mins=6,date_short="Dec 29, 2026",date_long="December 29, 2026",related=["ai-estimate-follow-up-contractors","five-minute-lead-follow-up-ai-workflow","reactivate-old-leads-ai-3-message-campaign"],
 title="How to Use AI for Invoice Reminders Without Sounding Rude",
 desc="A polite, three-step invoice reminder workflow for small businesses: the exact messages, the timing, and where AI helps and where it must stop.",
 intro="Late payment is rarely a fight. Most of the time it is a forgotten email, an invoice sitting in the wrong inbox, or a customer who meant to pay on Friday and got busy. The problem for a small business is that chasing money feels personal, so owners delay it, then send one frustrated message weeks later that damages the relationship. A short reminder sequence fixes that: predictable, polite and boring in the best way. AI can draft and personalize every step, but the amounts, dates and tone decisions stay with you.",
 sections=[("Step 1: Make the invoice easy to pay before you chase it","Most late payments are friction, not refusal. Before any reminder, check the invoice itself: is the amount clear, is the due date on it, is there one obvious way to pay, and does the customer know exactly what the charge is for? Put the job or service in the subject line, not just an invoice number nobody remembers. If you offer card payment, include the payment link in every reminder instead of making the customer ask for it. Then keep one simple tracker — customer, amount, due date, last reminder sent — so you always know who actually owes what. AI can help you clean up invoice descriptions and subject lines, but never let it invent an amount, a due date or a late fee. Those come from your records, every time."),
 ("Step 2: The three reminders (copy you can adapt)","Reminder one goes out a few days before the due date, friendly and short: 'Hi {name}, quick heads-up that invoice {number} for {service} ({amount}) is due on {date}. Here is the payment link if it helps: {link}. Thanks again for the work.' Reminder two goes out a few days after the due date and assumes an honest oversight: 'Hi {name}, just checking invoice {number} reached the right person — it was due {date} and I have not seen it come through. Want me to resend it?' That question works because it gives the customer an easy, face-saving reply. Reminder three, about two weeks late, is firmer and asks for a date, not a promise: 'Hi {name}, invoice {number} is now {days} days past due. Can you confirm the day it will be paid this week? If something is wrong with the invoice, tell me and I will fix it today.' Notice what none of them do: threaten, guilt-trip or mention other customers. Firm and specific beats emotional every time."),
 ("Step 3: Let AI personalize, not improvise","Paste your tracker rows into your AI tool and ask for one draft per customer using the templates above, under 60 words, with the real name, service, amount and date filled in. Then read every draft before sending. Delete anything AI added on its own: a discount for paying early that you never offered, a late fee that is not in your terms, or a deadline you did not set. If a customer has a genuine dispute or a payment plan with you, pull them out of the sequence entirely — an automated reminder landing in the middle of a sensitive conversation undoes weeks of goodwill. Send during business hours, from a real address or number the customer recognizes, and stop the sequence the moment they reply or pay."),
 ("Step 4: Fix the system so you chase less next month","Track which customers pay late twice. For repeat late payers, change the terms instead of writing better reminders: a deposit before work starts, payment on completion, or card details held securely by your payment provider with their permission. Shorten your standard due date if your invoices currently give a month by default — many local services can ask for payment within a week or on the day. And review the pattern monthly: if most late payments come from one type of job or one way of invoicing, that is the leak to fix. The goal is not to become a debt collector with better copy. It is to get paid on time while keeping the customer happy enough to call you again and recommend you.")],
 prompt="You are drafting invoice reminders for a small business. For each row I paste (customer name, service, invoice number, amount, due date, reminder stage 1, 2 or 3), write one message under 60 words: polite, specific, one clear ask. Stage 1 is a friendly heads-up before the due date, stage 2 assumes an oversight and offers to resend, stage 3 asks them to confirm the exact payment day. Never invent amounts, fees, discounts or deadlines. Flag any row with missing data instead of guessing.",
 mistake="Waiting until you are frustrated, then sending one long, emotional message. It makes a forgetful customer defensive and a good customer feel accused. Short, scheduled, polite reminders sent on time collect more money and keep more relationships than one angry chase sent late."),
 dict(slug="reactivate-old-leads-ai-3-message-campaign",cat="Phone & Leads",emoji="♻️",mins=7,date_short="Dec 28, 2026",date_long="December 28, 2026",related=["five-minute-lead-follow-up-ai-workflow","ai-estimate-follow-up-contractors","ai-review-replies-small-business-google"],
 title="How to Reactivate Old Leads With AI: A 3-Message Campaign for Local Businesses",
 desc="Turn quiet quotes and old inquiries into conversations again with a permission-first, three-message AI workflow — copy included.",
 intro="Every local business is sitting on a list it already paid for: people who asked for a quote, booked once and disappeared, or said 'not right now' six months ago. Most owners never contact them again because writing fifty personal follow-ups feels like a whole afternoon. AI changes the math on the writing. It does not change the rules of trust — and that is exactly where this workflow starts, because a reactivation campaign done badly burns the very list it was meant to save.",
 sections=[("Step 1: Build a clean list before you write anything","Export old inquiries, unclosed estimates and past customers into one spreadsheet with four columns: name, what they asked about, when they last heard from you, and how they gave you permission to contact them. Delete duplicates, wrong numbers, anyone who asked you to stop, and anyone whose details you cannot explain having. Only message people who contacted you or bought from you and agreed to hear from you; if you are not sure about permission, use email with a clear unsubscribe or ask first in person. Rules for marketing texts and emails vary by place and channel, so check what applies to your business before you send — this guide is a workflow, not legal advice. A smaller, clean list of eighty real names will outperform a scraped list of eight hundred strangers every time, and it will not get your number flagged as spam."),
 ("Step 2: Segment by reason, not by alphabet","Old leads went quiet for different reasons, so one blast message fits nobody. Sort your list into three simple groups. Group A asked for a price and never replied. Group B bought once and never came back. Group C said the timing was wrong. Each group gets the same three-message rhythm below, but the first line changes: Group A hears about their quote, Group B hears a genuine thank-you and a reason to return, Group C hears that the timing question is open again. Feed AI the group, the service and one true detail per person — the room they wanted painted, the haircut they booked, the repair they described — and ask for a draft under 45 words. That one real detail is the difference between 'checking in' spam and a message that feels like a person remembered them."),
 ("Step 3: The three messages (copy you can adapt)","Message one, day 0, reopens the conversation with no pitch: 'Hi {name}, it's {owner} from {business}. You asked about {service} back in {month} — did you ever get it sorted?' That last question is doing the work, because 'no, not yet' is an easy, honest reply. Message two, day 3, only to people who did not answer, adds one useful thing: a real opening in your calendar, a seasonal reason, or a short tip related to their job. 'We have two {service} slots open next week if it helps. Want me to hold one while you decide?' Message three, day 10, closes the loop politely: 'Last note from me, {name} — should I close your file, or keep you on the list for {season}?' People reply to that one surprisingly often, because it gives them permission to say no, and a clear no is still valuable data. Every message should identify your business and make stopping easy, in whatever way your channel requires."),
 ("Step 4: Let AI draft, let a human send","Use AI for the repetitive part: turning your spreadsheet rows into personal drafts, writing three tone options for each group, and summarizing replies into a simple status list — interested, not now, wrong person, stop. Keep a human on the sending and on every reply. Read each draft before it goes out and delete anything AI invented: a discount you never approved, a deadline that does not exist, a detail about their home or family that was not in your notes. Send in small batches during normal business hours, answer replies the same day, and stop the sequence the moment someone responds. Nothing kills a reactivation campaign faster than message two arriving after the customer already said yes to message one."),
 ("Step 5: Measure conversations, not just sales","Track four numbers per group: messages sent, replies, bookings or quotes restarted, and opt-outs. Replies are your early signal — if Group A answers and Group C does not, your timing message needs work, not your whole campaign. Note the exact words people use when they explain why they went quiet; price, timing and 'we hired someone else' each deserve a different next campaign. Then fix the leak that created the old list in the first place: a fast first reply and a short follow-up sequence for new leads, so next year's list is smaller because fewer people went quiet. Reactivation is a rescue, not a strategy — the strategy is never needing it as often.")],
 prompt="You are drafting reactivation messages for a local business. For each row I paste (name, service they asked about, month, group A/B/C), write one message under 45 words: identify the business, mention their service and month, end with one easy question. No discount, no invented deadline, no fake urgency. Flag any row missing a service or month instead of guessing.",
 mistake="Blasting the whole old list with one discount message. It reads as spam, trains people to ignore you, and wastes the personal detail that makes reactivation work. Segment first, ask one question, and earn the reply before you pitch."),
 dict(slug="ai-booking-reminders-barbershop-no-shows",cat="Barbershops",emoji="✂️",mins=6,
 title="AI Booking Reminders for Barbershops: Cut No-Shows Without Chasing Clients",
 desc="A simple reminder workflow for barbershops: when to send, what to write, and how to fill a cancelled chair fast.",
 intro="An empty chair at 10 a.m. is not a marketing problem. It is usually a reminder problem. The client meant to come, life got in the way, and nobody gave them an easy moment to confirm or reschedule. AI does not fix that by being clever. It fixes it by sending the right short message at the right time, every time, without the barber stopping mid-fade to type.",
 sections=[("The 3-message rhythm that works","Send three touches, no more. First, an instant confirmation when the booking is made, with date, time, barber and address. Second, a reminder the day before that asks for a one-tap reply: confirm or reschedule. Third, a short same-day note two hours before with parking or arrival details. More than three messages feels like spam and trains clients to ignore you."),
 ("Copy you can use today","Day-before message: 'Hi {name}, you're booked with {barber} tomorrow at {time}. Reply YES to confirm, or tap here to move it: {link}'. Same-day: 'See you at {time} today, {name}. Running late? Reply here and we will do our best.' Notice what is missing: discounts, long explanations and guilt. Short messages get answered."),
 ("Fill the cancelled chair in 10 minutes","When someone cancels, the win is speed. Keep a waitlist of clients who asked for earlier slots. The moment a chair opens, message the first three people on that list with one clear offer: 'A {time} slot just opened today with {barber}. Want it? Reply YES and it is yours.' First yes wins, the others get a polite 'taken, you are still first in line next time.' That single workflow can recover several appointments a month."),
 ("What to automate, what to keep human","Automate confirmations, reminders, reschedule links and waitlist offers. Keep a human on complaints, price questions and anything emotional. AI drafts are fine for routine replies, but a person should read anything that could cost you a regular. The goal is not a robot shop. The goal is a shop where no client is forgotten.")],
 prompt="Write a friendly barbershop reminder under 35 words. Include name, barber, date and time. Offer confirm or reschedule. No discount, no emoji overload.",
 mistake="Sending reminders only on the morning of the appointment. By then the client who forgot has already made other plans, and the chair is hard to refill."),
 dict(slug="chatgpt-prompts-realtors-listing-descriptions",cat="Real Estate",emoji="🏠",mins=7,
 title="7 ChatGPT Prompts Realtors Can Use for Better Listing Descriptions",
 desc="Practical prompts for listing copy, open-house posts and follow-up emails — with the fact-check step most agents skip.",
 intro="A listing description has one job: make the right buyer book a showing. Generic AI copy fails because it sounds like every other house on the street — 'stunning', 'must-see', 'won't last long'. The fix is not a better adjective. It is feeding the model real, specific facts and forcing it to write for one clear buyer.",
 sections=[("Start with facts, not adjectives","Before any prompt, list ten concrete facts: light, layout, lot, schools, commute, updates with years, outdoor space, storage, noise, and one honest drawback. Then prompt: 'Write a 150-word listing description using only these facts. No invented features. Lead with the strongest fact for a young family.' Specifics sell. Superlatives do not."),
 ("Prompts for the whole listing week","One: the main description from your fact list. Two: a 40-word version for portals. Three: three social captions, each built around a different room. Four: an open-house invitation with date, parking and what to look for. Five: a follow-up email to visitors that asks one question. Six: a price-improvement post that explains value without sounding desperate. Seven: a plain-English summary of HOA or tax details you provide."),
 ("The fact-check step most agents skip","AI will happily invent a renovated kitchen. Read every line against your fact list and delete anything you did not supply: square footage, school names, 'new roof', walking distances. Fair-housing rules also apply to AI text exactly as they apply to yours, so remove language about who should live there and describe the property, not the buyer."),
 ("Make it sound like you","Paste two of your past descriptions that performed well and ask for the same voice: sentence length, warmth, local references. Then edit the first line yourself. Buyers can smell copy-paste. One human sentence at the top changes how the whole listing feels.")],
 prompt="Using only the facts below, write a 150-word listing description. Lead with morning light in the kitchen. No invented features, no 'stunning' or 'must-see'. End with a showing invitation.",
 mistake="Letting AI invent upgrades, distances or school assignments. One wrong fact can kill trust and create legal trouble."),
 dict(slug="ai-review-replies-small-business-google",cat="Reviews",emoji="⭐",mins=6,
 title="How to Reply to Google Reviews With AI (Without Sounding Like a Robot)",
 desc="A review-reply system for small businesses: templates for 5-star, 3-star and 1-star reviews that still sound human.",
 intro="Replies to reviews are not really for the person who wrote the review. They are for the next fifty people deciding whether to call you. A thoughtful reply says: this business notices, cares and fixes problems. AI can draft those replies in seconds, but only if you give it rules that keep it human.",
 sections=[("The 5-star reply: specific beats sweet","Thank them, name one specific detail from their review, and invite them back for a concrete reason. 'Thanks, Maria — glad the Saturday crew got you in and out before your event. See you for the next trim.' That takes ten seconds to personalize and reads nothing like a template, even though the structure is one."),
 ("The 3-star reply: agree with the true part","Three-star reviews usually contain one real complaint inside a fair review. Acknowledge that exact point, say what changed, and keep it short. Do not argue, do not explain your whole operation, and do not offer a bribe. Future readers are watching how you handle 'pretty good, but…'."),
 ("The 1-star reply: calm, brief, offline","Apologize for the experience, state one fact if needed, and move the conversation to a phone number or email. Never diagnose the customer's motives in public and never paste a legal defense. Prompt AI for tone, then edit hard: 'Draft a calm 60-word reply. Apologize once. No excuses. Offer a direct contact.'"),
 ("Batch it weekly, not daily","Set one 20-minute block a week. Draft all replies with AI, personalize one detail in each, publish. Businesses that reply to everything, every week, look alive. Businesses that replied to everything in 2023 and stopped look closed.")],
 prompt="Draft three replies to this review: warm, professional, and brief. Under 60 words each. Mention one specific detail from the review. No generic 'we value your feedback'.",
 mistake="Pasting the same 'Thank you for your feedback!' under every review. Readers notice, and it signals nobody is really there."),
 dict(slug="ai-phone-answering-vs-voicemail-small-business",cat="Phone & Leads",emoji="📞",mins=7,
 title="AI Phone Answering vs. Voicemail: What Small Businesses Actually Need",
 desc="When an AI receptionist pays for itself, when voicemail is enough, and the questions to ask before you buy.",
 intro="Every missed call is a coin flip: the caller either leaves a message, calls back, or calls your competitor. For trades, clinics and shops, the third option is common because the need is urgent. AI phone answering promises to catch those calls. Sometimes it is worth it. Sometimes a better voicemail setup does the same job for free.",
 sections=[("Do the missed-call math first","For one week, count missed calls and estimate how many were new customers. If you miss two calls a week and one job is worth $300, catching even a quarter of them matters. If you miss two calls a month, fix your greeting and callback habit before buying software."),
 ("What good AI answering actually does","It answers in your business name, asks what the caller needs, captures name, number and urgency, books or reschedules if connected to your calendar, and texts you a summary. The summary is the product. A transcript you never read helps nobody; a text that says 'Maria, water heater leaking, wants today, number attached' changes your afternoon."),
 ("Where it still fails","Accents, background noise, complicated pricing questions and upset callers can trip it up. It should never quote firm prices, give medical or legal advice, or pretend to be a human when asked directly. Set clear escape routes: 'Let me have a person call you back within the hour.'"),
 ("Questions to ask any vendor","Can it transfer to a real person? What happens after hours? Does it integrate with my calendar? Can I read transcripts? What does it cost per minute, not just per month? And can I cancel monthly? If a vendor dodges the per-minute question, keep walking.")],
 prompt="Write a 20-second voicemail greeting for a plumbing company: friendly, states callback time, offers texting as a faster option, no jargon.",
 mistake="Buying AI answering before counting missed calls. Measure the leak before you pay to plug it."),
 dict(slug="ai-content-calendar-cleaning-business",cat="Cleaning Businesses",emoji="🧹",mins=6,
 title="A 30-Day AI Content Calendar for a Cleaning Business (That Takes 1 Hour)",
 desc="Thirty post ideas for cleaners, grouped by week, plus prompts that turn one job photo into a week of content.",
 intro="Cleaning businesses do not need to go viral. They need nearby homeowners to remember their name the week they decide to hire help. That takes steady, local, believable posts — before-and-afters, small tips, real kitchens. AI helps most with the blank page: turning one job into several posts without repeating yourself.",
 sections=[("Week 1: proof","Post a before-and-after, a short client quote with permission, your service area list, what is included in a deep clean, and a photo of your team or supplies. Proof beats promises. Every post should answer one question: why trust these people in my home?"),
 ("Week 2: useful tips","How to keep a shower door clear, the five-minute nightly kitchen reset, what cleaners wish clients did before a visit, pet-hair tricks, and how often each room really needs attention. Tips get saved and shared, and they position you as the expert without a sales pitch."),
 ("Week 3: offers and openings","Announce real openings: 'Two recurring slots opened in {neighborhood} for Tuesdays.' Specific scarcity works because it is true. Add a move-in/move-out checklist, a gift-card post for new parents, and a referral thank-you."),
 ("Week 4: people and trust","Introduce one team member, show your checklist, explain your guarantee, share a funny small moment from a job (no client details), and recap the month with your best before-and-after. People hire people they feel they know.")],
 prompt="Turn this job note into 3 social posts: a before-and-after caption, a useful tip, and a short story. Local, friendly, under 60 words each. No hype.",
 mistake="Posting stock photos of spotless mansions. Real local homes, even imperfect ones, convert better because neighbors recognize themselves."),
 dict(slug="ai-estimate-follow-up-contractors",cat="Contractors",emoji="🔨",mins=6,
 title="Estimate Follow-Up for Contractors: The AI Workflow That Wins Quiet Jobs",
 desc="Most estimates die in silence, not rejection. A follow-up sequence that revives quotes without being pushy.",
 intro="A homeowner who asked for an estimate and went quiet usually has not chosen someone else. They got busy, the price needed a conversation at home, or life intervened. Contractors who follow up politely win a surprising share of those jobs — but follow-up is the first thing dropped when the crew is busy. That is exactly what a simple AI-assisted sequence is for.",
 sections=[("The 4-touch sequence","Day 1: thank them and recap scope and price in writing. Day 3: one useful detail — start-date availability, material note, or a photo of similar work. Day 7: a direct, easy question: 'Still thinking it over, or should I close the file?' Day 21: a final helpful note with a seasonal reason to decide. Each message under 60 words."),
 ("Make replying effortless","End every follow-up with a question that can be answered in three words: 'Want me to hold a start date?' or 'Is the price the main concern?' Long messages with five questions get postponed. One question gets answered from the couch."),
 ("Handle the price objection with options","When price is the blocker, AI can help draft options: phase the work, change a material, or split payments if you offer them. Never let AI invent discounts you did not approve. Give it your real options and let it phrase them clearly."),
 ("Track it like a pipeline","Every estimate gets a status: sent, following up, won, lost, later. Review the list every Friday for ten minutes. The sequence sends the messages; your job is only to answer replies like a human.")],
 prompt="Write a polite estimate follow-up under 55 words. Recap the job in one line, mention one start-date option, end with one easy question. Not pushy.",
 mistake="One follow-up, then silence. The second and third polite touches are where quiet jobs come back to life."),
 dict(slug="ai-menu-descriptions-restaurants",cat="Restaurants",emoji="🍽️",mins=6,
 title="AI Menu Descriptions That Make People Hungry (and Order More)",
 desc="How restaurants can rewrite menu copy with AI: sensory detail, honest ingredients, and descriptions that sell the margin.",
 intro="Menu descriptions quietly decide what people order. 'Grilled chicken with rice' and 'char-grilled chicken, smoked paprika, lemon rice and crispy skin' can be the same plate at two different prices in the guest's mind. AI is good at this rewrite — if you feed it the real dish and stop it from inventing ingredients.",
 sections=[("Give it the truth of the dish","List protein, cooking method, sauce, sides, texture and heat level. Then prompt for 18 words, sensory but honest. If the chicken is not smoked, the word smoked does not appear. Guests forgive simple menus; they do not forgive being misled."),
 ("Sell the margin, gently","Your high-margin dishes deserve the best copy and the best position. Ask AI for three versions of those descriptions and pick the one that sounds like your kitchen. Add one story detail where true: family recipe, local farm, house-made sauce. Story is seasoning."),
 ("Keep the whole menu consistent","Rewrite in one pass with one voice guide: warm, plain-spoken, no 'mouthwatering' or 'delectable'. Consistency makes a menu feel professional, and it makes prices feel considered rather than random."),
 ("Test, do not guess","Change descriptions on five dishes, watch the mix for two weeks, keep what moves. Menus are experiments with better lighting. AI gives you variants fast; your sales data picks the winner.")],
 prompt="Rewrite this dish in 18 words or fewer. Use only the ingredients listed. Sensory, honest, no 'mouthwatering', no invented cooking methods.",
 mistake="Letting AI add truffle, smoked, house-made or local claims that are not true. One false detail can cost a regular."),
 dict(slug="reduce-no-shows-appointment-business-ai",cat="Appointments",emoji="📅",mins=7,
 title="How Appointment Businesses Reduce No-Shows With AI (Beyond Reminders)",
 desc="Deposits, waitlists, smart overbooking and reschedule links: the full no-show system for clinics, salons and studios.",
 intro="Reminders help, but they are only one layer. Businesses that depend on booked time — salons, clinics, studios, tutors — lose real money to empty slots, and the fix is a system: make booking clear, make rescheduling easy, make cancelling cost something small, and refill fast when it happens anyway.",
 sections=[("Make rescheduling easier than ghosting","Most no-shows are not rude; they are people who could not face a phone call to move the appointment. A one-tap reschedule link in every reminder converts ghosts into rebookings. AI chat can handle the back-and-forth of finding a new time without staff involvement."),
 ("Small deposits, clearly explained","A modest deposit or card hold, credited to the visit, changes behavior more than any reminder. Explain it warmly at booking: 'We hold your spot with a $20 deposit, applied to your visit.' Track who no-shows repeatedly and apply the policy evenly."),
 ("Waitlists that actually refill","Keep a live waitlist by service and preferred times. When a slot opens, message three matched clients at once with a deadline to claim. Speed matters more than fairness here; the first yes fills the chair."),
 ("Read your own patterns","No-shows cluster: Monday mornings, first-time clients, long gaps between booking and visit. Shorten booking windows for new clients, double-remind the risky slots, and schedule buffer work you can do if a slot empties. Data turns frustration into a plan.")],
 prompt="Write a warm deposit policy message under 45 words for a salon. Explain the hold, that it applies to the visit, and how to reschedule free up to 24 hours before.",
 mistake="Punishing everyone for a few repeat no-shows. Target the pattern, keep booking friendly for reliable clients."),
 dict(slug="ai-tools-stack-small-business-under-50",cat="Tool Stacks",emoji="🧰",mins=7,
 title="The $50/Month AI Stack for a Small Business: What to Buy First",
 desc="A lean AI tool stack for small teams: chat, scheduling, reviews and content — in the order that pays back fastest.",
 intro="Small businesses do not need twelve AI subscriptions. They need four jobs done reliably: answer customers faster, book and remind without chasing, keep reviews flowing, and publish content without a blank page. Here is a lean stack, in buying order, that stays near fifty dollars a month.",
 sections=[("First: one good AI assistant","Pick one general assistant your team will actually open daily — for drafting replies, summarizing calls, rewriting posts and building checklists. One tool used well beats three trials nobody logs into. Train it with your prices, policies and voice in a shared doc."),
 ("Second: scheduling with reminders","Online booking plus automatic confirmations, reminders and reschedule links. This is usually the fastest payback in the whole stack because it directly protects booked revenue. Choose based on calendar fit and message quality, not feature count."),
 ("Third: review requests and replies","Automate the ask after a completed job, then draft replies with AI and personalize one detail. Reviews compound: they lift search visibility and conversion at the same time, month after month, for almost no ongoing effort."),
 ("Fourth: one content helper","A design tool with AI features for posts, flyers and simple video captions. Keep templates in your colors so every post looks like the same business. Skip specialized AI writers until the first three layers are habits.")],
 prompt="Audit this list of subscriptions for a 5-person business. Flag overlaps, suggest what to cancel, and rank what to keep by revenue impact.",
 mistake="Buying tools before fixing the workflow. A reminder system cannot save a calendar nobody updates."),
 dict(slug="five-minute-lead-follow-up-ai-workflow",cat="Phone & Leads",emoji="⚡",mins=6,
 title="The 5-Minute Lead Follow-Up: An AI Workflow for Businesses That Hate Losing Jobs",
 desc="Why speed-to-lead decides who gets the job, and a simple automated workflow that replies in minutes, day or night.",
 intro="When a homeowner requests quotes from three companies, the job often goes to whoever replies first with something useful — not whoever is cheapest. Speed signals competence. But owners are on ladders, in kitchens and under sinks. A five-minute automated first reply, done right, buys you the conversation.",
 sections=[("What the first reply must contain","Four things: thanks by name, one sentence showing you understood the job, the next step with a time attached, and one easy question. 'Hi Ana, thanks for the photos of the fence. I can visit Thursday or Friday to measure. Which suits you?' That message wins replies because it moves things forward."),
 ("After-hours is where it pays most","Leads arrive at 9 p.m. when competitors are dark. An instant, honest reply — 'Got it, we will confirm a visit time by 8 a.m.' — keeps the lead warm without pretending a human is awake. Set expectations, then beat them in the morning."),
 ("Qualify without interrogating","Ask one question at a time across the conversation: location, timeline, budget range if appropriate. AI can collect these in chat or text and summarize for you. A form with twelve fields is where leads go to die."),
 ("Close the loop every morning","Automation starts conversations; humans finish them. Review overnight leads first thing, reply personally, and move each one to a status. The workflow fails only when nobody owns the morning review.")],
 prompt="Write a first reply to a new lead under 50 words: use their name, reference their job in one line, offer two visit times, end with one question.",
 mistake="An instant reply that says nothing: 'Thanks, we will be in touch.' Speed without substance still loses the job."),
]

CSS="""
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#0f172a;background:#f8fafc;line-height:1.65}
a{color:#6d28d9;text-decoration:none}a:hover{text-decoration:underline}
header{position:sticky;top:0;z-index:10;background:rgba(10,10,30,.92);backdrop-filter:blur(8px);color:#fff}
.nav{max-width:1120px;margin:auto;display:flex;gap:22px;align-items:center;padding:14px 20px;flex-wrap:wrap}
.logo{font-weight:900;font-size:22px;color:#fff;letter-spacing:-.5px}.logo span{color:#facc15}
.nav a{color:#e2e8f0;font-weight:600;font-size:15px}
.hero{background:linear-gradient(135deg,#111827,#4c1d95 55%,#b45309);color:#fff;padding:72px 20px 64px;text-align:center}
.hero h1{font-size:clamp(34px,6vw,60px);line-height:1.05;margin:0 auto 16px;max-width:850px;letter-spacing:-1.5px}
.hero p{font-size:19px;color:#e0e7ff;max-width:700px;margin:0 auto 26px}
.btn{display:inline-block;background:#facc15;color:#111827;font-weight:800;padding:13px 24px;border-radius:999px}
.btn2{display:inline-block;border:2px solid #fff;color:#fff;font-weight:700;padding:11px 22px;border-radius:999px;margin-left:10px}
.wrap{max-width:1120px;margin:auto;padding:36px 20px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:22px}
.card{background:#fff;border:1px solid #e2e8f0;border-radius:18px;padding:24px;box-shadow:0 4px 18px rgba(15,23,42,.05)}
.card:hover{transform:translateY(-3px);transition:.2s;box-shadow:0 12px 28px rgba(15,23,42,.1)}
.tag{display:inline-block;background:#ede9fe;color:#6d28d9;font-weight:800;font-size:12px;padding:4px 10px;border-radius:999px;text-transform:uppercase;letter-spacing:.5px}
.card h3{margin:12px 0 8px;font-size:21px;line-height:1.3}.card h3 a{color:#0f172a}
.meta{color:#64748b;font-size:14px}
.ad{border:2px dashed #cbd5e1;background:#fff;border-radius:14px;color:#94a3b8;text-align:center;padding:26px;margin:28px auto;max-width:820px;font-size:13px;letter-spacing:2px;text-transform:uppercase}
article{max-width:780px;margin:auto;background:#fff;padding:44px 34px;border-radius:20px;border:1px solid #e2e8f0}
article h1{font-size:clamp(28px,5vw,42px);line-height:1.15;letter-spacing:-1px}
article h2{margin-top:34px;font-size:25px}
.prompt{background:#111827;color:#fde68a;border-radius:14px;padding:18px 20px;font-family:ui-monospace,monospace;font-size:15px}
.callout{background:#fef9c3;border-left:5px solid #facc15;padding:16px 20px;border-radius:10px}
footer{background:#0b0b1e;color:#cbd5e1;padding:40px 20px;text-align:center}footer a{color:#facc15}
.search{width:100%;max-width:560px;padding:14px 18px;border-radius:999px;border:0;font-size:16px;margin-top:24px}
h2.sec{font-size:32px;letter-spacing:-.8px}
@media(max-width:640px){article{padding:28px 20px}.btn2{margin:10px 0 0}}

:root{--ink:#0f172a;--violet:#6d28d9;--gold:#facc15;--muted:#64748b}
html{scroll-behavior:smooth}body{text-rendering:optimizeLegibility}
:focus-visible{outline:3px solid var(--gold);outline-offset:3px;border-radius:6px}
.skip{position:absolute;left:-9999px}.skip:focus{left:12px;top:12px;background:#fff;color:#111;padding:10px 14px;z-index:99}
.hero{position:relative;overflow:hidden;background:radial-gradient(700px 380px at 85% 10%,rgba(250,204,21,.35),transparent 60%),radial-gradient(800px 500px at 10% 90%,rgba(124,58,237,.55),transparent 60%),linear-gradient(135deg,#0b1026,#3b1470 58%,#92400e)}
.hero-inner{max-width:1120px;margin:auto;display:grid;grid-template-columns:1.15fr .85fr;gap:42px;align-items:center;text-align:left;perspective:1100px}
.hero h1{margin-left:0}.hero p{margin-left:0}.eyebrow{display:inline-block;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.35);padding:6px 12px;border-radius:999px;font-weight:800;font-size:13px;letter-spacing:.4px}
.scene{transform-style:preserve-3d;transform:rotateY(-14deg) rotateX(7deg);animation:floaty 7s ease-in-out infinite}
.panel{background:rgba(255,255,255,.96);color:var(--ink);border-radius:22px;padding:22px;box-shadow:28px 34px 60px rgba(0,0,0,.35);transform:translateZ(35px)}
.panel h3{margin:0 0 12px}.row{display:flex;justify-content:space-between;gap:12px;background:#f5f3ff;border-radius:12px;padding:11px 13px;margin:9px 0;font-weight:700}.row b{color:var(--violet)}
.mini{transform:translateZ(85px) translateY(-18px);background:var(--gold);color:#111827;border-radius:16px;padding:14px 16px;font-weight:900;box-shadow:18px 22px 38px rgba(0,0,0,.3);width:max-content;max-width:100%}
@keyframes floaty{0%,100%{transform:rotateY(-14deg) rotateX(7deg) translateY(0)}50%{transform:rotateY(-10deg) rotateX(4deg) translateY(-12px)}}
.trust{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:16px;margin:26px 0}.trust div{background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:18px}.trust strong{display:block;font-size:20px}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0 26px}.chips a{background:#ede9fe;color:#4c1d95;font-weight:800;padding:8px 13px;border-radius:999px}
.card{content-visibility:auto;contain-intrinsic-size:220px}.card:hover{transform:translateY(-5px) rotateX(1deg)}
.ebook{display:grid;grid-template-columns:.8fr 1.2fr;gap:34px;align-items:center;background:linear-gradient(135deg,#111827,#4c1d95);color:#fff;border-radius:26px;padding:36px;margin:38px 0;overflow:hidden}
.book{aspect-ratio:3/4;max-width:300px;margin:auto;background:linear-gradient(145deg,#facc15,#f59e0b);color:#111827;border-radius:8px 20px 20px 8px;padding:28px;box-shadow:-14px 0 0 #92400e,28px 30px 50px rgba(0,0,0,.4);transform:perspective(900px) rotateY(-18deg) rotateX(4deg)}
.book strong{font-size:34px;line-height:1.05;display:block}.book span{display:block;margin-top:18px;font-weight:800}
.faq details{background:#fff;border:1px solid #e2e8f0;border-radius:14px;padding:16px 20px;margin:12px 0}.faq summary{font-weight:900;cursor:pointer}
.crumb{font-size:14px;color:var(--muted);margin-bottom:14px}
@media(max-width:820px){.hero-inner,.ebook{grid-template-columns:1fr}.scene{max-width:520px}.hero{text-align:left}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}.scene,.book{transform:none}}
"""

def page(title,desc,body,path=""):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}/{path}"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website"><meta property="og:image" content="{SITE}/og.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(title)}"><meta name="twitter:description" content="{html.escape(desc)}"><meta name="robots" content="index,follow,max-image-preview:large"><meta name="theme-color" content="#111827"><meta property="og:site_name" content="AI Workflow Lab"><meta property="og:locale" content="en_US"><link rel="manifest" href="/manifest.webmanifest">
<meta name="google-adsense-account" content="ca-pub-6745225826185156"><script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6745225826185156" crossorigin="anonymous"></script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-C7XW7VH5J1"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-C7XW7VH5J1');</script>
<link rel="stylesheet" href="/style.css"><link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🧪</text></svg>">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebSite","name":"AI Workflow Lab","url":"{SITE}/"}}</script></head><body><a class="skip" href="#main">Skip to content</a>
<header><nav class="nav"><a class="logo" href="/">AI Workflow <span>Lab</span></a><a href="/">Home</a><a href="/#guides">Guides</a><a href="/playbook.html">Playbook</a><a href="/about.html">About</a><a href="/contact.html">Contact</a><a href="/privacy.html">Privacy</a></nav></header>
{body}
<footer><p><strong>AI Workflow Lab</strong> — practical AI workflows for small businesses and small teams.</p>
<p><a href="/playbook.html">Playbook</a> · <a href="/news.html">Daily AI News</a> · <a href="/about.html">About</a> · <a href="/contact.html">Contact</a> · <a href="/privacy.html">Privacy Policy</a> · <a href="/terms.html">Terms</a></p>
<p>© 2026 AI Workflow Lab. Content is educational, not professional advice.</p></footer></body></html>"""

def adslot(label):
    return f'<!-- AdSense slot: {label}. Paste your approved AdSense unit code here. --><div class="ad">Advertisement</div>'

open(BASE+"/style.css","w").write(CSS)

cards=""
for a in ARTICLES:
    cards+=f"""<div class="card" data-title="{html.escape(a['title'].lower())} {a['cat'].lower()}"><span class="tag">{a['emoji']} {a['cat']}</span>
<h3><a href="/articles/{a['slug']}.html">{a['title']}</a></h3><p>{a['desc']}</p><p class="meta">{a.get('date_short','Dec 27, 2026')} · {a['mins']} min read</p></div>"""

home=f"""<section class="hero"><div class="hero-inner"><div><span class="eyebrow">⚡ New practical guide + AI news every day</span><h1>AI workflows that win customers, not just save minutes.</h1>
<p>Practical, tested playbooks for barbershops, realtors, cleaners, contractors and small teams — real prompts, real copy, no hype.</p>
<a class="btn" href="#guides">Read the guides</a><a class="btn2" href="/playbook.html">Preview the Playbook</a>
<br><label class="skip" for="q">Search guides</label><input class="search" id="q" type="search" autocomplete="off" placeholder="Search guides: barbershop, reviews, leads..."></div>
<div class="scene" aria-hidden="true"><div class="mini">⚡ Reply in 5 minutes</div><div class="panel"><h3>Today in the Lab</h3><div class="row"><span>New lead</span><b>Replied</b></div><div class="row"><span>Appointment</span><b>Confirmed</b></div><div class="row"><span>Google review</span><b>Answered</b></div><div class="row"><span>Quiet estimate</span><b>Followed up</b></div></div></div></div></section>
<main class="wrap" id="main">{adslot('home-top')}
<h2 class="sec" id="guides">Latest guides</h2><div class="chips"><a href="#guides">All guides</a><a href="/articles/five-minute-lead-follow-up-ai-workflow.html">⚡ Leads</a><a href="/articles/reduce-no-shows-appointment-business-ai.html">📅 No-shows</a><a href="/articles/ai-review-replies-small-business-google.html">⭐ Reviews</a><a href="/news.html">🗞️ Daily AI News</a></div><div class="grid" id="grid">{cards}</div>
{adslot('home-bottom')}
<div class="trust"><div><strong>Copy you can use</strong>Prompts and messages, not theory.</div><div><strong>Human reviewed</strong>AI assists; a person checks every guide.</div><div><strong>Built for local business</strong>Bookings, reviews, leads and follow-up.</div><div><strong>Updated daily</strong>One guide and one sourced AI brief.</div></div>
<section class="ebook"><div class="book"><small>AI WORKFLOW LAB</small><strong>The 5-Minute AI Follow-Up Playbook</strong><span>Prompts · Scripts · Checklists</span></div><div><span class="eyebrow">📘 In production</span><h2>Turn fast replies into booked jobs.</h2><p>Our first playbook is being built for small businesses: first-reply scripts, quote follow-up, no-show recovery, review requests and old-lead reactivation — with copy-and-paste templates.</p><p><strong>No checkout yet.</strong> Join the preview list and tell us your business type so we build the version you actually need.</p><a class="btn" href="mailto:guatavosilva20276@gmail.com?subject=Playbook%20preview%20list">Join the preview list</a> <a class="btn2" href="/playbook.html">See what is inside</a></div></section>
<section class="faq"><h2 class="sec">Questions, answered straight</h2><details><summary>Is this only for tech companies?</summary><p>No. The Lab is built for barbershops, cleaners, contractors, realtors, restaurants and other local teams.</p></details><details><summary>Do I need expensive AI tools?</summary><p>No. Start with the workflow and messages. Several guides show a lean stack and what to buy first.</p></details><details><summary>Will AI replace my staff?</summary><p>That is not the goal. Automate reminders and first replies; keep humans on complaints, pricing and trust.</p></details></section>
<section class="card" style="margin-top:10px"><h2>New guide every day</h2><p>We publish one practical AI workflow daily: a real business problem, the exact messages and prompts, and the mistake to avoid. Bookmark us and check back tomorrow.</p></section>
</main><script>document.getElementById('q').addEventListener('input',e=>{{const v=e.target.value.toLowerCase();document.querySelectorAll('#grid .card').forEach(c=>c.style.display=c.dataset.title.includes(v)?'':'none')}})</script>"""
open(BASE+"/index.html","w").write(page("AI Workflow Lab — Practical AI for Small Businesses","Tested AI workflows, prompts and copy for barbershops, realtors, cleaners, contractors and small teams.",home))

for a in ARTICLES:
    secs="".join(f"<h2>{h}</h2><p>{p}</p>" for h,p in a["sections"])
    related="".join(f'<li><a href="/articles/{b["slug"]}.html">{b["title"]}</a></li>' for b in ARTICLES if b["slug"]!=a["slug"])[:0]
    rel=[b for b in ARTICLES if b["slug"] in a.get("related",[])] or [b for b in ARTICLES if b["slug"]!=a["slug"]][:3]
    related="".join(f'<li><a href="/articles/{b["slug"]}.html">{b["title"]}</a></li>' for b in rel)
    body=f"""<main class="wrap" id="main"><article><span class="tag">{a['emoji']} {a['cat']}</span>
<h1>{a['title']}</h1><p class="meta">By Gustavo Silva, AI Workflow Lab · {a.get('date_long','December 27, 2026')} · {a['mins']} min read</p>
<p><strong>{a['desc']}</strong></p><p>{a['intro']}</p>{adslot('article-top')}{secs}
<h2>Copy-paste prompt</h2><div class="prompt">{html.escape(a['prompt'])}</div>
<h2>The mistake to avoid</h2><div class="callout">{a['mistake']}</div>
{adslot('article-bottom')}
<div class="callout"><strong>Building next:</strong> The 5-Minute AI Follow-Up Playbook, with scripts and checklists for leads, quotes, no-shows and reviews. <a href="/playbook.html">Preview what is inside</a>.</div><h2>Keep reading</h2><ul>{related}</ul></article></main>"""
    open(f"{BASE}/articles/{a['slug']}.html","w").write(page(a["title"]+" | AI Workflow Lab",a["desc"],body,f"articles/{a['slug']}.html"))

pages={
"playbook.html":("The 5-Minute AI Follow-Up Playbook | AI Workflow Lab","Preview the upcoming AI Workflow Lab playbook: scripts, prompts and checklists for fast lead follow-up, quotes, no-shows and reviews.",
"""<main class="wrap" id="main"><section class="ebook"><div class="book"><small>AI WORKFLOW LAB</small><strong>The 5-Minute AI Follow-Up Playbook</strong><span>Prompts · Scripts · Checklists</span></div><div><span class="eyebrow">📘 In production — no checkout yet</span><h1>Reply first. Follow up kindly. Book more jobs.</h1><p>A practical playbook for small businesses that lose work in the silence between a lead, a quote and a booking.</p><a class="btn" href="mailto:guatavosilva20276@gmail.com?subject=Playbook%20preview%20list">Join the preview list</a></div></section><article><h2>What is inside</h2><ul><li>First-reply scripts for text, WhatsApp, email and DMs</li><li>Quote follow-up on day 0, day 2, day 7 and a polite final note</li><li>Appointment reminders and no-show recovery</li><li>Review requests and replies that sound human</li><li>Old-lead reactivation campaign</li><li>Prompts by niche: barbers, cleaners, contractors, realtors and restaurants</li><li>Human-review checklist before anything reaches a customer</li><li>14-day implementation plan and editable trackers</li></ul><h2>Who it is for</h2><p>Owners and small teams who are busy doing the work and cannot sit beside the phone. It is not a get-rich-quick course and it does not promise sales. It gives you a faster, consistent system you still control.</p><h2>Help shape it</h2><p>Email your business type and the follow-up problem that costs you most. Early readers help us prioritize templates and catch unclear English before launch.</p><p><a class="btn" href="mailto:guatavosilva20276@gmail.com?subject=Playbook%20preview%20list">Email the Lab</a></p></article></main>"""),
"about.html":("About AI Workflow Lab","Who we are and how we test AI workflows for small businesses.",
"""<main class="wrap" id="main"><article><h1>About AI Workflow Lab</h1>
<p>AI Workflow Lab publishes practical AI playbooks for small businesses and small teams: barbershops, realtors, cleaning companies, contractors, restaurants and local services.</p>
<p>We are run by Gustavo Silva, founder of a small digital services studio in Goiânia, Brazil, where we build booking, automation and customer-acquisition systems for local businesses. The workflows on this site come from that real client work: the messages, prompts and sequences that actually get replies, bookings and reviews.</p>
<h2>How we work</h2><p>Every guide starts from a real business problem, includes copy you can use today, and names the mistake to avoid. We use AI tools in our research and drafting, and a human reviews, fact-checks and edits every article before publication. We do not publish invented statistics, fake reviews or tool claims we have not reasoned through.</p>
<h2>What we do not do</h2><p>No get-rich-quick promises, no mass-generated filler, no medical, legal or financial advice. If a workflow needs a human, we say so.</p>
<p>Questions or a workflow you want tested? <a href="/contact.html">Contact us</a>.</p></article></main>"""),
"contact.html":("Contact AI Workflow Lab","Contact AI Workflow Lab with questions, corrections or workflow requests.",
"""<main class="wrap" id="main"><article><h1>Contact</h1>
<p>Questions, corrections, or a small-business workflow you want us to test and write up? We read everything.</p>
<p><strong>Email:</strong> <a href="mailto:guatavosilva20276@gmail.com">guatavosilva20276@gmail.com</a></p>
<p>Please include your business type and the problem you are trying to solve. We reply within a few business days. For corrections, link the article and tell us what is wrong — accuracy matters more than pride.</p>
</article></main>"""),
"privacy.html":("Privacy Policy | AI Workflow Lab","Privacy policy for AI Workflow Lab, including cookies and advertising disclosure.",
"""<main class="wrap" id="main"><article><h1>Privacy Policy</h1><p class="meta">Last updated: December 27, 2026</p>
<h2>What we collect</h2><p>AI Workflow Lab is a static content site. We do not require accounts. If you email us, we keep your message to reply. Our hosting provider may log standard technical data such as IP address, browser type and pages visited for security. We use Google Analytics 4 to measure visits and pages viewed in aggregate.</p>
<h2>Cookies and advertising</h2><p>This site may display advertising served by Google AdSense or similar networks. Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads based on your visits. You may opt out of personalized advertising by visiting <a href="https://www.google.com/settings/ads" rel="noopener">Google Ads Settings</a>. You can also manage cookies in your browser settings.</p>
<h2>Third-party links</h2><p>Articles may link to external tools and resources. We are not responsible for their privacy practices; review their policies before sharing personal data.</p>
<h2>Children</h2><p>This site is intended for business owners and professionals and is not directed at children under 13.</p>
<h2>Changes and contact</h2><p>We may update this policy; changes appear on this page with a new date. Questions: <a href="mailto:guatavosilva20276@gmail.com">guatavosilva20276@gmail.com</a>.</p></article></main>"""),
"terms.html":("Terms | AI Workflow Lab","Terms of use for AI Workflow Lab content.",
"""<main class="wrap" id="main"><article><h1>Terms of Use</h1><p class="meta">Last updated: December 27, 2026</p>
<p>Content on AI Workflow Lab is educational and provided as-is, without warranties. AI tools change quickly; verify pricing, features and policies with each vendor before buying. Nothing here is legal, medical, tax or financial advice.</p>
<p>You may use the prompts and message templates in your own business. You may not republish articles wholesale without permission. We may update or remove content at any time.</p>
<p>Questions: <a href="/contact.html">contact us</a>.</p></article></main>"""),
}
for fn,(t,d,b) in pages.items():
    open(BASE+"/"+fn,"w").write(page(t,d,b,fn))

urls=[(SITE+"/","2026-12-30")]+[(f"{SITE}/articles/{a['slug']}.html","2026-12-30" if a.get("date_short")=="Dec 30, 2026" else "2026-12-29" if a.get("date_short")=="Dec 29, 2026" else "2026-12-28" if a.get("date_short")=="Dec 28, 2026" else "2026-12-27") for a in ARTICLES]+[(f"{SITE}/{p}","2026-12-27") for p in pages]
open(BASE+"/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
 "\n".join(f"<url><loc>{u}</loc><lastmod>{d}</lastmod></url>" for u,d in urls)+"\n</urlset>")
open(BASE+"/ads.txt","w").write("google.com, pub-6745225826185156, DIRECT, f08c47fec0942fa0\n")
open(BASE+"/robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
open(BASE+"/manifest.webmanifest","w").write('{"name":"AI Workflow Lab","short_name":"AI Lab","start_url":"/","display":"standalone","background_color":"#111827","theme_color":"#111827","icons":[]}')
open(BASE+"/vercel.json","w").write('{"headers":[{"source":"/(.*)","headers":[{"key":"X-Content-Type-Options","value":"nosniff"},{"key":"Referrer-Policy","value":"strict-origin-when-cross-origin"}]},{"source":"/style.css","headers":[{"key":"Cache-Control","value":"public, max-age=86400"}]},{"source":"/og.jpg","headers":[{"key":"Cache-Control","value":"public, max-age=604800, immutable"}]}]}')
open(BASE+"/404.html","w").write(page("Page not found | AI Workflow Lab","Page not found.",
'<main class="wrap" id="main"><article><h1>Page not found</h1><p>That guide moved or never existed. <a href="/">Browse all guides</a>.</p></article></main>'))

# OG image
img=Image.new("RGB",(1200,630),(17,24,39)); dr=ImageDraw.Draw(img)
for x in range(1200):
    dr.line([(x,0),(x,630)],fill=(17+int(x/1200*60),24,39+int(x/1200*110)))
try:
    f1=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",92)
    f2=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",40)
except: f1=f2=ImageFont.load_default()
dr.text((70,180),"AI Workflow Lab",font=f1,fill=(250,204,21))
dr.text((72,310),"Practical AI workflows for small businesses",font=f2,fill=(255,255,255))
dr.text((72,375),"Real prompts. Real copy. No hype.",font=f2,fill=(224,231,255))
img.save(BASE+"/og.jpg",quality=90)
print("built",len(ARTICLES),"articles")

# --- Daily AI News (updated daily, original summaries with sources) ---
NEWS_DATE="Wednesday, December 30, 2026"
NEWS=[
 ("Google says attacker copied Gemini model code over Christmas","Google said on Tuesday that an intruder broke into a standalone cloud testing environment on December 24 and 25 and obtained copies of code from versions of two of its AI models, Gemini 4 Hydrogen and Gemini 4 Carbon, by exploiting a vulnerability involving an employee credential. Google said there are no signs of model tampering or unauthorized access to customer, user or training data, and that it is working with law enforcement. For a small business the lesson is plain: one employee credential was the door, so multi-factor authentication and least-privilege access are not enterprise luxuries.","https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/","Google"),
 ("France warns of AI-fueled cyberattacks of 'unprecedented' intensity","France is facing a wave of cyberattacks of unprecedented scope and intensity, fueled by the growing capabilities of artificial intelligence, Prime Minister Sebastien Lecornu said on Wednesday, Reuters reported. He said France is working with European AI leaders, including French startup Mistral, on cyberdefense tools, after attacks this week hit the lower house of parliament's website and a tax authority service. Your business is not a parliament, but the same cheap, automated attacks scan small websites too — keep software updated and backups tested.","https://www.reuters.com/legal/litigation/france-facing-wave-cyberattacks-unprecedented-intensity-pm-lecornu-says-2026-12-30/","Reuters"),
 ("Five AI CEOs called to testify before Congress on February 9","The US House Energy and Commerce Committee will hold a hearing with the CEOs of leading AI companies on February 9, incoming chairman Frank Pallone Jr. said on Tuesday, Reuters reported. The witness list names Anthropic's Dario Amodei, Alphabet's Sundar Pichai, Meta's Mark Zuckerberg, OpenAI's Sam Altman and SpaceX's Elon Musk. Nothing changes for your business today, but rules discussed there can later shape pricing, disclosure and what AI tools are allowed to do — worth one headline check in February.","https://www.reuters.com/world/us-house-panel-sets-february-hearing-with-leading-ai-executives-2026-12-29/","Reuters"),
 ("Meta AI chief apologizes for remarks about humans in leaked audio","Meta's chief AI officer Alexandr Wang apologized on Tuesday for language he used at a private event last summer, after The New York Times reported it had obtained audio of him disparaging human intelligence compared with AI and predicting AI would be better at building businesses, CNN reported. Wang said his language was 'totally dumb and wrong', that he had been asked to explore provocative scenarios, and that excerpts were taken out of context. For owners, the useful part is the forecast debate itself: even inside the labs, how fast AI replaces work is argued, not settled.","https://www.cnn.com/2026/12/30/business/meta-ai-chief-alexandr-wang-apology-hnk?cid=external-feeds_iluminar_meta","CNN"),
 ("Codex Cloud now previews iPhone apps without a Mac","OpenAI has added live iPhone and iPad app previews to Codex Cloud, 9to5Mac reported: you describe an app in ChatGPT, try it beside the chat, and ask for changes without touching a Mac. The preview runs in a browser and supports only part of Apple's SwiftUI toolkit, opening the link does not install anything, and building and shipping the real app still needs a Mac with Xcode; previews are available to ChatGPT Plus, Pro and Business users with Codex Cloud access. For a small business with an app idea, that is a cheap way to test the concept before paying anyone to build it.","https://9to5mac.com/2026/12/28/codex-cloud-iphone-ipad-app-previews/","9to5Mac"),
 ("Anthropic warns some Claude cloud-session files may be missing","Anthropic told users of Claude Code on the web and Claude Cowork to check files from cloud sessions used between 5:40 and 6:30 a.m. ET on Sunday, December 27, because an upstream cloud provider problem may have left some files missing or damaged, Tech Times reported. Anthropic marked the incident resolved the same morning and advised anyone who finds a problem to continue in a new session without deleting the old one. If your team lets AI agents produce documents in the cloud, download the finished files — a resolved status page does not restore your copy.","https://www.techtimes.com/articles/333054/20261228/claude-code-claude-cowork-files-may-missing-anthropic-widens-warning-window-50-minutes.htm","Tech Times"),
]
news_cards="".join(f'<div class="card"><span class="tag">🗞️ Daily AI News</span><h3>{t}</h3><p>{s}</p><p class="meta">Source: <a href="{u}" rel="noopener nofollow">{n}</a></p></div>' for t,s,u,n in NEWS)
news_body=f"""<main class="wrap" id="main"><h1 style="font-size:clamp(30px,5vw,46px);letter-spacing:-1px">Daily AI News</h1>
<p class="meta">{NEWS_DATE} · Updated daily · Original summaries, sources linked — we never copy articles.</p>
{adslot('news-top')}<div class="grid">{news_cards}</div>{adslot('news-bottom')}
<section class="card"><h2>How this page works</h2><p>Every day we scan the AI news, pick the stories that matter to small businesses and small teams, and rewrite them in our own words with a link to the source. No copied text, no invented numbers. Yesterday's brief is replaced by today's.</p></section></main>"""
open(BASE+"/news.html","w").write(page("Daily AI News | AI Workflow Lab","Today's AI news summarized for small businesses: tools, costs, security and what to do about it.",news_body,"news.html"))
import json as _json
open(BASE+"/news.json","w").write(_json.dumps({"date":NEWS_DATE,"items":[{"title":t,"summary":s,"source_url":u,"source":n} for t,s,u,n in NEWS]},indent=1))
# home teaser + nav link injection
for fn in ["index.html"]:
    p=BASE+"/"+fn; h=open(p).read()
    h=h.replace('<a href="/#guides">Guides</a>','<a href="/#guides">Guides</a><a href="/news.html">Daily AI News</a>')
    teaser=f'<h2 class="sec">🗞️ Daily AI News — {NEWS_DATE}</h2><div class="grid">'+news_cards[:0]+ "".join(f'<div class="card"><h3><a href="/news.html">{t}</a></h3><p>{s[:140]}…</p></div>' for t,s,u,n in NEWS[:3])+'</div><p><a class="btn" href="/news.html">Read today\'s brief</a></p>'
    h=h.replace('<h2 class="sec" id="guides">',teaser+'<h2 class="sec" id="guides">')
    open(p,"w").write(h)
for root,dirs,files in os.walk(BASE):
    for fn in files:
        if fn.endswith(".html") and fn!="index.html":
            p=os.path.join(root,fn); h=open(p).read()
            if "/news.html\">Daily" not in h:
                h=h.replace('<a href="/#guides">Guides</a>','<a href="/#guides">Guides</a><a href="/news.html">Daily AI News</a>')
                open(p,"w").write(h)
# sitemap add news
sm=open(BASE+"/sitemap.xml").read()
if "news.html" not in sm:
    sm=sm.replace("</urlset>",f"<url><loc>{SITE}/news.html</loc><lastmod>2026-12-30</lastmod></url>\n</urlset>")
    open(BASE+"/sitemap.xml","w").write(sm)
print("news added",len(NEWS))
