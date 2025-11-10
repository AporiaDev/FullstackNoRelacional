import { useAuth } from '../context/AuthContext'
import { useCart } from '../context/CartContext'
import '../styles/ProductCard.css'

const ProductCard = ({ product }) => {
  const { isAuthenticated } = useAuth()
  const { addToCart } = useCart()

  const handleAddToCart = () => {
    if (!isAuthenticated) {
      alert('Debes iniciar sesión para agregar productos al carrito')
      return
    }
    
    if (product.quantity <= 0) {
      alert('Este producto está agotado')
      return
    }
    
    addToCart(product)
    alert('Producto agregado al carrito')
  }

  return (
    <div className="product-card">
      <div className="product-image">
        {product.image ? (
          <img src={product.image} alt={product.name} />
        ) : (
          <div className="product-placeholder">📦</div>
        )}
      </div>
      <div className="product-info">
        <h3 className="product-name">{product.name}</h3>
        <p className="product-description">{product.description}</p>
        <div className="product-footer">
          <span className="product-price">${product.price.toFixed(2)}</span>
          <span className="product-stock">
            {product.quantity > 0 ? `Stock: ${product.quantity}` : 'Agotado'}
          </span>
        </div>
        <button
          className="add-to-cart-btn"
          onClick={handleAddToCart}
          disabled={product.quantity <= 0}
        >
          {product.quantity > 0 ? 'Agregar al Carrito' : 'Agotado'}
        </button>
      </div>
    </div>
  )
}

export default ProductCard

