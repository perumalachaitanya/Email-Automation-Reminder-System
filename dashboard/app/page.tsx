'use client'

import { useState } from 'react'

export default function Home() {

  const [name, setName] = useState('')
  const [email, setEmail] = useState('')
  const [title, setTitle] = useState('')
  const [datetime, setDatetime] = useState('')
  const [message, setMessage] = useState('')

  async function createReminder() {

    try {

      const response = await fetch(
        'http://127.0.0.1:8000/create-reminder',
        {
          method: 'POST',

          headers: {
            'Content-Type': 'application/json'
          },

          body: JSON.stringify({

            name: name,

            email: email,

            title: title,

            date: datetime.split('T')[0],

            time: datetime.split('T')[1].slice(0,5)
          })
        }
      )

      const data = await response.json()

      console.log(data)

      setMessage(
        '✅ Reminder Scheduled Successfully'
      )

    } catch (error) {

      console.log(error)

      setMessage(
        '❌ Failed To Schedule Reminder'
      )
    }
  }

  return (

    <main className="min-h-screen bg-gradient-to-br from-slate-900 via-blue-950 to-slate-900 text-white">

      <div className="max-w-7xl mx-auto px-6 py-10">

        <div className="text-center mb-14">

          <h1 className="text-6xl font-extrabold mb-4 bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent">

            Email Automation System

          </h1>

          <p className="text-gray-300 text-xl">

            Smart Reminder Scheduling & Automated Email Delivery

          </p>

        </div>

        <div className="grid md:grid-cols-3 gap-8 mb-14">

          <div className="bg-white/10 backdrop-blur-lg border border-white/20 rounded-3xl p-8 shadow-2xl hover:scale-105 transition-all duration-300">

            <h2 className="text-5xl font-bold text-cyan-400">
              120
            </h2>

            <p className="mt-3 text-lg text-gray-200">
              Emails Sent
            </p>

          </div>

          <div className="bg-white/10 backdrop-blur-lg border border-white/20 rounded-3xl p-8 shadow-2xl hover:scale-105 transition-all duration-300">

            <h2 className="text-5xl font-bold text-green-400">
              98%
            </h2>

            <p className="mt-3 text-lg text-gray-200">
              Success Rate
            </p>

          </div>

          <div className="bg-white/10 backdrop-blur-lg border border-white/20 rounded-3xl p-8 shadow-2xl hover:scale-105 transition-all duration-300">

            <h2 className="text-5xl font-bold text-red-400">
              2
            </h2>

            <p className="mt-3 text-lg text-gray-200">
              Failed Emails
            </p>

          </div>

        </div>

        <div className="bg-white/10 backdrop-blur-xl border border-white/20 rounded-[40px] shadow-2xl p-10 max-w-4xl mx-auto">

          <h2 className="text-4xl font-bold mb-10 text-center text-cyan-300">

            ⏰ Schedule Email Reminder

          </h2>

          <div className="grid gap-6">

            <input
              type="text"
              placeholder="Enter Name"
              value={name}
              onChange={(e) => setName(e.target.value)}
              className="bg-white/10 border border-white/20 p-5 rounded-2xl text-lg outline-none focus:ring-4 focus:ring-cyan-500 placeholder:text-gray-400"
            />

            <input
              type="email"
              placeholder="Enter Email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="bg-white/10 border border-white/20 p-5 rounded-2xl text-lg outline-none focus:ring-4 focus:ring-cyan-500 placeholder:text-gray-400"
            />

            <input
              type="text"
              placeholder="Reminder Title"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              className="bg-white/10 border border-white/20 p-5 rounded-2xl text-lg outline-none focus:ring-4 focus:ring-cyan-500 placeholder:text-gray-400"
            />

            <input
              type="datetime-local"
              value={datetime}
              onChange={(e) => setDatetime(e.target.value)}
              className="bg-white/10 border border-white/20 p-5 rounded-2xl text-lg outline-none focus:ring-4 focus:ring-cyan-500 text-gray-300"
            />

            <button
              onClick={createReminder}
              className="bg-gradient-to-r from-cyan-500 to-blue-600 hover:scale-105 transition-all duration-300 text-white text-xl py-5 rounded-2xl font-bold shadow-2xl"
            >

              🚀 Schedule Reminder

            </button>

            {message && (

              <div className="bg-green-500/20 border border-green-400 text-green-300 text-center py-4 rounded-2xl text-lg font-semibold mt-3">

                {message}

              </div>

            )}

          </div>

        </div>

      </div>

    </main>
  )
}