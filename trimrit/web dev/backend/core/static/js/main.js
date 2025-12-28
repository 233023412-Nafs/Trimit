async function addToCart(productId, btnEl) {
  try {
    if (btnEl) {
      btnEl.disabled = true;
      btnEl.innerText = "Adding...";
    }

    const res = await fetch(`/api/cart/add/${productId}/`);
    const data = await res.json();

    if (!data.ok) {
      alert("Failed to add to cart");
      return;
    }

    // Update the Cart count in navbar
    const cartCountEl = document.getElementById("cartCount");
    if (cartCountEl) cartCountEl.textContent = data.cart_count;

    // Small feedback
    if (btnEl) {
      btnEl.innerText = "Added ✓";
      setTimeout(() => {
        btnEl.disabled = false;
        btnEl.innerText = "Add to Cart";
      }, 800);
    }
  } catch (e) {
    console.error(e);
    alert("Error adding to cart. Check console.");
    if (btnEl) {
      btnEl.disabled = false;
      btnEl.innerText = "Add to Cart";
    }
  }
}
async function addToCart(productId) {
  try {
    const res = await fetch(`/api/cart/add/${productId}/`, {
      method: "GET",
      headers: { "X-Requested-With": "XMLHttpRequest" },
    });

    const data = await res.json();

    if (data.ok) {
      const el = document.getElementById("cartCount");
      if (el) el.textContent = data.cart_count;

      // optional small feedback
      alert("Added to cart ✅");
    } else {
      alert("Could not add to cart ❌");
    }
  } catch (e) {
    console.error(e);
    alert("Error adding to cart ❌");
  }
}
