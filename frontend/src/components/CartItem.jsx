import { useCart } from '../context/CartContext'
import '../styles/CartItem.css'

const CartItem = ({ item }) => {
  const { updateQuantity, removeFromCart } = useCart()

  const handleQuantityChange = (e) => {
    const newQuantity = parseInt(e.target.value)
    updateQuantity(item.id, newQuantity)
  }

  const handleRemove = () => {
    if (window.confirm('¿Estás seguro de eliminar este producto del carrito?')) {
      removeFromCart(item.id)
    }
  }

  return (
    <div className="cart-item">
      <div className="cart-item-image">
        {item.image ? (
          <img src={item.image} alt={item.name} />
        ) : (
          <div className="cart-item-placeholder">📦</div>
        )}
      </div>
      <div className="cart-item-info">
        <h3 className="cart-item-name">{item.name}</h3>
        <p className="cart-item-description">{item.description}</p>
        <div className="cart-item-controls">
          <div className="quantity-control">
            <label>Cantidad:</label>
            <input
              type="number"
              min="1"
              max={item.quantity}
              value={item.quantity}
              onChange={handleQuantityChange}
              className="quantity-input"
            />
          </div>
          <div className="cart-item-price">
            ${(item.price * item.quantity).toFixed(2)}
          </div>
          <button className="remove-btn" onClick={handleRemove}>
            Eliminar
          </button>
        </div>
      </div>
    </div>
  )
}

export default CartItem

