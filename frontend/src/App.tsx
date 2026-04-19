import { useState, useEffect } from 'react'
import './App.css'
import { Plus, Wallet, TrendingUp, History, Edit2, Trash2, X } from 'lucide-react'

type Expense = {
  id: number
  item_name: string
  amount: number
  date: string
  category: string
}

type MonthlyReport = {
  month: string
  total_spending: number
  category_breakdown: Record<string, number>
}

const CATEGORIES = [
  "Food", "Rent", "Entertainment", "Personal Items", 
  "Fuel", "Groceries", "Subscriptions", "Utilities"
]

function App() {
  const [expenses, setExpenses] = useState<Expense[]>([])
  const [report, setReport] = useState<MonthlyReport | null>(null)
  const [loading, setLoading] = useState(false)
  const [status, setStatus] = useState<{ type: 'success' | 'error', message: string } | null>(null)
  const [editingId, setEditingId] = useState<number | null>(null)
  
  // Form state
  const [itemName, setItemName] = useState('')
  const [amount, setAmount] = useState('')
  const [category, setCategory] = useState(CATEGORIES[0])
  const [date, setDate] = useState(new Date().toISOString().split('T')[0])

  const API_URL = import.meta.env.VITE_API_URL || (import.meta.env.DEV ? '/api' : '')

  const fetchData = async () => {
    setLoading(true)
    try {
      const [expensesRes, reportRes] = await Promise.all([
        fetch(`${API_URL}/expenses/`),
        fetch(`${API_URL}/reporting/monthly/`)
      ])
      
      if (!expensesRes.ok || !reportRes.ok) {
        throw new Error('Failed to fetch data from API')
      }

      const expensesData = await expensesRes.json()
      const reportData = await reportRes.json()
      setExpenses(expensesData)
      setReport(reportData)
    } catch (error) {
      console.error("Error fetching data:", error)
      setStatus({ type: 'error', message: 'Could not connect to the backend server. Make sure it is running!' })
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchData()
  }, [])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!itemName || !amount) return
    
    setLoading(true)
    setStatus(null)

    const url = editingId 
      ? `${API_URL}/expenses/${editingId}`
      : `${API_URL}/expenses/`
    
    const method = editingId ? 'PUT' : 'POST'

    try {
      const response = await fetch(url, {
        method,
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          item_name: itemName,
          amount: parseFloat(amount),
          date,
          category
        })
      })
      
      if (response.ok) {
        setItemName('')
        setAmount('')
        setEditingId(null)
        setStatus({ type: 'success', message: editingId ? 'Expense updated successfully!' : 'Expense added successfully!' })
        fetchData()
        
        // Clear success message after 3 seconds
        setTimeout(() => setStatus(null), 3000)
      } else {
        const errorData = await response.json()
        throw new Error(errorData.detail || 'Failed to process expense')
      }
    } catch (error: any) {
      console.error("Error processing expense:", error)
      setStatus({ type: 'error', message: `Error: ${error.message}` })
    } finally {
      setLoading(false)
    }
  }

  const handleEdit = (expense: Expense) => {
    setEditingId(expense.id)
    setItemName(expense.item_name)
    setAmount(expense.amount.toString())
    setCategory(expense.category)
    setDate(expense.date)
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }

  const handleDelete = async (id: number) => {
    if (!window.confirm('Are you sure you want to delete this expense?')) return

    setLoading(true)
    try {
      const response = await fetch(`${API_URL}/expenses/${id}`, {
        method: 'DELETE'
      })
      
      if (response.ok) {
        setStatus({ type: 'success', message: 'Expense deleted successfully!' })
        fetchData()
        setTimeout(() => setStatus(null), 3000)
      } else {
        throw new Error('Failed to delete expense')
      }
    } catch (error: any) {
      console.error("Error deleting expense:", error)
      setStatus({ type: 'error', message: `Error: ${error.message}` })
    } finally {
      setLoading(false)
    }
  }

  const cancelEdit = () => {
    setEditingId(null)
    setItemName('')
    setAmount('')
    setCategory(CATEGORIES[0])
    setDate(new Date().toISOString().split('T')[0])
  }

  return (
    <div className="app-container">
      <header className="header">
        <h1>Expense Tracker</h1>
      </header>

      {/* Monthly Summary */}
      <section className="card">
        <div className="dashboard-stats">
          <div>
            <p style={{ margin: 0, opacity: 0.7, fontSize: '0.9rem', fontWeight: 600 }}>Total Monthly Spending</p>
            <div className="total-spending">
              ${report?.total_spending.toFixed(2) || '0.00'}
            </div>
          </div>
          <TrendingUp size={48} className="trending-icon" style={{ color: '#6366f1', opacity: 0.8 }} />
        </div>
        
        {report && Object.entries(report.category_breakdown).map(([cat, amt]) => (
          amt > 0 && (
            <div key={cat} className="chart-row">
              <div className="chart-label">
                <span>{cat}</span>
                <span>${amt.toFixed(2)}</span>
              </div>
              <div className="chart-bar-container">
                <div 
                  className="chart-bar" 
                  style={{ 
                    width: `${(amt / report.total_spending) * 100}%`,
                    background: `var(--color-${cat.replace(/\s+/g, '')})`
                  }}
                />
              </div>
            </div>
          )
        ))}
      </section>

      {/* Add/Edit Expense Form */}
      <section className={`card ${editingId ? 'editing-mode' : ''}`}>
        <h2 style={{ marginTop: 0, display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          {editingId ? <Edit2 size={24} /> : <Plus size={24} />} 
          {editingId ? 'Edit Expense' : 'New Expense'}
        </h2>
        
        {status && (
          <div className={`status-message status-${status.type}`}>
            {status.message}
          </div>
        )}

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <input 
              type="text" 
              placeholder="What did you buy?" 
              value={itemName}
              onChange={(e) => setItemName(e.target.value)}
              required
            />
          </div>
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem', marginBottom: '1rem' }}>
            <input 
              type="number" 
              step="0.01" 
              placeholder="Amount" 
              value={amount}
              onChange={(e) => setAmount(e.target.value)}
              required
            />
            <input 
              type="date" 
              value={date}
              onChange={(e) => setDate(e.target.value)}
              required
            />
          </div>
          <div className="form-group">
            <select value={category} onChange={(e) => setCategory(e.target.value)}>
              {CATEGORIES.map(cat => (
                <option key={cat} value={cat}>{cat}</option>
              ))}
            </select>
          </div>
          <div style={{ display: 'flex', gap: '1rem' }}>
            <button type="submit" disabled={loading} style={{ flex: 2 }}>
              {editingId ? 'Update Expense' : 'Add Expense'}
            </button>
            {editingId && (
              <button type="button" onClick={cancelEdit} className="cancel-btn" style={{ flex: 1, background: '#666' }}>
                Cancel
              </button>
            )}
          </div>
        </form>
      </section>

      {/* Recent History */}
      <section className="card">
        <h2 style={{ marginTop: 0, display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <History size={24} /> Recent Expenses
        </h2>
        <div className="expense-list">
          {expenses.length === 0 ? (
            <p style={{ textAlign: 'center', opacity: 0.5 }}>No expenses logged yet.</p>
          ) : (
            expenses.slice(0, 10).map(expense => (
              <div key={expense.id} className="expense-item">
                <div className="expense-info">
                  <h3>{expense.item_name}</h3>
                  <p>{expense.category} • {new Date(expense.date).toLocaleDateString()}</p>
                </div>
                <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
                  <div className="expense-amount">
                    -${expense.amount.toFixed(2)}
                  </div>
                  <div className="expense-actions">
                    <button onClick={() => handleEdit(expense)} className="icon-btn edit">
                      <Edit2 size={18} />
                    </button>
                    <button onClick={() => handleDelete(expense.id)} className="icon-btn delete">
                      <Trash2 size={18} />
                    </button>
                  </div>
                </div>
              </div>
            ))
          )}
        </div>
      </section>
    </div>
  )
}

export default App
