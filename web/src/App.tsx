import { useState } from 'react'
import './App.css'

type Message = {
  role: string,
  text: string
}

function App() {
  const [question, setQuestion] = useState("")
  const [chat, setChat] = useState<Message[]>([{
    role: "bot",
    text: "Hi, ask me anything about Beev!"
  }])
  

  const handleSubmit = (e: React.SubmitEvent<HTMLFormElement>) => {
    e.preventDefault()
    setChat([...chat, {role: "user", text: question}])
    fetch(`${import.meta.env.VITE_API_URL}/chat`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        question
      })
    })
    .then(response => response.json())
    .then(data => setChat(prev => [...prev, {role: "bot", text: data.answer}]))
    setQuestion("")
  }

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setQuestion(e.target.value)
  }

  return (
    <div className='messages'>
      <div className='chat-list'>
        {chat.map(item => (
          <p className={item.role}>
            <span>{item.text}</span>
          </p>
        ))}
      </div>
      
      <form className='chat-form' onSubmit={handleSubmit}>
        <input className='chat-input' type="text" value={question} onChange={handleChange}/>
        <input className='chat-submit' type="submit" />
      </form>
    </div>
  )
}

export default App
