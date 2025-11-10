import { useState, useEffect } from 'react'
import { productsAPI } from '../api/api'
import ProductCard from '../components/ProductCard'
import '../styles/Home.css'

const Home = () => {
  const [products, setProducts] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    const fetchProducts = async () => {
      try {
        setLoading(true)
        const data = await productsAPI.getAll()
        setProducts(data)
        setError(null)
      } catch (err) {
        setError('Error al cargar los productos')
        console.error(err)
      } finally {
        setLoading(false)
      }
    }

    fetchProducts()
  }, [])

  if (loading) {
    return <div className="loading">Cargando productos...</div>
  }

  if (error) {
    return <div className="error">{error}</div>
  }

  return (
    <div className="home">
      <h1 className="home-title">Nuestros Productos</h1>
      {products.length === 0 ? (
        <div className="no-products">No hay productos disponibles</div>
      ) : (
        <div className="products-grid">
          {products.map((product) => (
            <ProductCard key={product.id} product={product} />
          ))}
        </div>
      )}
    </div>
  )
}

export default Home

