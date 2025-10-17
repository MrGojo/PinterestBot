import React from 'react';

const Header = () => {
  return (
    <header className="header">
      <div className="header-content">
        <a href="/" className="logo">
          📌 Pin Generator
        </a>
        <nav>
          <ul className="nav-links">
            <li><a href="#home">Home</a></li>
            <li><a href="#features">Features</a></li>
            <li><a href="#help">Help</a></li>
          </ul>
        </nav>
      </div>
    </header>
  );
};

export default Header;
