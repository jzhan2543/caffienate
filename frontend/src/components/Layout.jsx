export default function Layout({ children }) {
  return (
    <div className="app">
      <header className="header">
        <h1>Caffienate</h1>
        <p className="tagline">Track flat white prices near you</p>
      </header>
      <main className="content">{children}</main>
    </div>
  )
}
