import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import { useCart } from '../context/CartContext'
import { ordersAPI } from '../api/api'
import CartItem from '../components/CartItem'
import '../styles/Cart.css'

const Cart = () => {
  const { cartItems, getTotalPrice, clearCart } = useCart()
  const { isAuthenticated } = useAuth()
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const navigate = useNavigate()

  const handleCheckout = async () => {
    if (!isAuthenticated) {
      navigate('/login')
      return
    }

    if (cartItems.length === 0) {
      setError('El carrito está vacío')
      return
    }

    setLoading(true)
    setError('')

    try {
      const orderData = {
        items: cartItems.map((item) => ({
          product_id: item.id,
          name: item.name,
          price: item.price,
          quantity: item.quantity,
        })),
      }

      await ordersAPI.create(orderData)
      clearCart()
      alert('¡Pedido realizado exitosamente!')
      navigate('/')
    } catch (err) {
      setError(
        err.response?.data?.detail || 'Error al realizar el pedido. Intenta nuevamente.'
      )
    } finally {
      setLoading(false)
    }
  }

  if (!isAuthenticated) {
    return (
      <div className="cart">
        <div className="cart-message">
          <h2>Debes iniciar sesión para ver tu carrito</h2>
          <button onClick={() => navigate('/login')} className="login-redirect-btn">
            Ir a Iniciar Sesión
          </button>
        </div>
      </div>
    )
  }

  return (
    <div className="cart">
      <h1 className="cart-title">Mi Carrito</h1>
      
      {cartItems.length === 0 ? (
        <div className="cart-empty">
          <p>Tu carrito está vacío</p>
          <button onClick={() => navigate('/')} className="shop-btn">
            Ir a Comprar
          </button>
        </div>
      ) : (
        <>
          <div className="cart-items">
            {cartItems.map((item) => (
              <CartItem key={item.id} item={item} />
            ))}
          </div>
          
          <div className="cart-summary">
            <div className="cart-total">
              <h2>Total: ${getTotalPrice().toFixed(2)}</h2>
            </div>
            {error && <div className="error-message">{error}</div>}
            <button
              className="checkout-btn"
              onClick={handleCheckout}
              disabled={loading}
            >
              {loading ? 'Procesando...' : 'Realizar Pedido'}
            </button>
          </div>
        </>
      )}
    </div>
  )
}

export default Cart

