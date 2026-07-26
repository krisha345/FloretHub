console.log("✅ script.js loaded");

// ================= CART STORAGE =================
let cart = JSON.parse(localStorage.getItem("cart")) || [];

function showToast(message) {
  const toast = document.getElementById("toast");
  if (!toast) return;

  toast.innerText = message;
  toast.classList.add("show");

  setTimeout(() => {
    toast.classList.remove("show");
  }, 2000);
}



// ================= ADD TO CART =================
// function addToCart(name, price, image, btn) {
//   if (!isAuthenticated) {
//     window.location.href = "/login/?next=" + window.location.pathname;
//     return;
//   }

//   const existing = cart.find(item => item.name === name);

//   if (existing) {
//     existing.qty += 1;
//   } else {
//     cart.push({ name, price, image, qty: 1 });
//   }

//   localStorage.setItem("cart", JSON.stringify(cart));
//   updateCartCount();
//   showToast(name + " added to cart 🛒");
// }
function addToCart(name, price, image, btn) {
  if (!isAuthenticated) {
    window.location.href = "/login/?next=" + window.location.pathname;
    return;
  }

  let cart = JSON.parse(localStorage.getItem("cart")) || [];

  const existing = cart.find(item => item.name === name);

  if (existing) {
    existing.quantity += 1;   // ✅ changed
  } else {
    cart.push({
      name: name,
      price: price,
      image: image,
      quantity: 1             // ✅ changed
    });
  }

  localStorage.setItem("cart", JSON.stringify(cart));
  updateCartCount();
  showToast(name + " added to cart 🛒");
}



// ================= BUY NOW =================
function buyNow(name, price, image) {
  if (!isAuthenticated) {
    window.location.href = "/login/?next=" + window.location.pathname;
    return;
  }

  cart = [{ name, price, image, quantity: 1 }];

  localStorage.setItem("cart", JSON.stringify(cart));
  window.location.href = "/cart/";
}


// ================= CART COUNT =================
// function updateCartCount() {
//   const el = document.getElementById("cart-count");
//   if (!el) return;

//   let total = 0;
//   cart.forEach(i => total += i.quantity);

//   el.innerText = total;
// }
function updateCartCount() {
    let cart = JSON.parse(localStorage.getItem("cart")) || [];
    
    let totalItems = 0;
    cart.forEach(item => {
        totalItems += item.quantity;
    });

    document.getElementById("cart-count").innerText = totalItems;
}


// ================= CART PAGE RENDER =================
function renderCart() {
  const cartItems = document.getElementById("cart-items");
  const totalEl = document.getElementById("cart-total");
  if (!cartItems) return;

  cartItems.innerHTML = "";
  let total = 0;

  if (cart.length === 0) {
    cartItems.innerHTML = "<p>Your cart is empty.</p>";
    if (totalEl) totalEl.innerText = 0;
    return;
  }

  cart.forEach((item, index) => {
    total += item.price * item.quantity;


    cartItems.innerHTML += `
      <div class="cart-item">
        <img src="${item.image}" alt="${item.name}">

        <div style="flex:1">
          <h4>${item.name}</h4>
          <p>₹${item.price}</p>

          <div class="qty-box">
            <button onclick="changeQty(${index}, -1)">−</button>
            <span>${item.quantity}</span>

            <button onclick="changeQty(${index}, 1)">+</button>
          </div>
        </div>

        <button class="remove-btn" onclick="removeItem(${index})">✖</button>
      </div>
    `;
  });

  if (totalEl) totalEl.innerText = total;
}

// ================= REMOVE ITEM =================
function removeItem(index) {
  cart.splice(index, 1);
  localStorage.setItem("cart", JSON.stringify(cart));
  updateCartCount();
  renderCart();
}
// ================= QTY =================
// function changeQty(index, change) {
//   cart[index].qty += change;

//   if (cart[index].qty <= 0) {
//     cart.splice(index, 1); // remove item
//   }

//   localStorage.setItem("cart", JSON.stringify(cart));
//   updateCartCount();
//   renderCart();
// }
function changeQty(index, change) {
  cart[index].quantity += change;

  if (cart[index].quantity <= 0) {
    cart.splice(index, 1);
  }

  localStorage.setItem("cart", JSON.stringify(cart));
  updateCartCount();
  renderCart();
}

// ================= INIT =================
document.addEventListener("DOMContentLoaded", () => {
  updateCartCount();
  renderCart();
});

/* ===== CHECKOUT ===== */
// const checkoutForm = document.getElementById("checkout-form");

// if (checkoutForm) {
//   checkoutForm.addEventListener("submit", function (e) {
//     e.preventDefault();

//     const name = document.getElementById("name").value.trim();
//     const phone = document.getElementById("phone").value.trim();
//     const address = document.getElementById("address").value.trim();

//     if (!name || !phone || !address) {
//       alert("Please fill all details");
//       return;
//     }
// fetch("/create-order/")
//   .then(res => res.json())
//   .then(order => {

//     const options = {
//       key: "rzp_test_XXXXXXXXXX", // 🔑 replace with your key
//       amount: order.amount,
//       currency: "INR",
//       name: "Floret Hub",
//       order_id: order.id,

//       handler: function (response) {
//         fetch("/verify-payment/", {
//           method: "POST",
//           headers: {
//             "Content-Type": "application/json",
//             "X-CSRFToken": csrftoken
//           },
//           body: JSON.stringify({ 
//             razorpay_order_id: response.razorpay_order_id,
//             razorpay_payment_id: response.razorpay_payment_id,
//             razorpay_signature: response.razorpay_signature,

//       // 👇 VERY IMPORTANT
//       user_id: USER_ID,
//       amount: TOTAL_AMOUNT
//     })
//   })
//   .then(res => res.json())
//   .then(data => {
//     if (data.status === "success") {
//       window.location.href = "/success/";
//     }
//   });
      
//       }
//     };

//     const rzp = new Razorpay(options);
//     rzp.open();
//   })
//   .catch(err => {
//     console.error("Order creation failed:", err);
//     alert("Unable to start payment");
//   });

//     const rzp = new Razorpay(options);
//     rzp.open();

//   }); // ✅ THIS WAS MISSING
// }
const checkoutForm = document.getElementById("checkout-form");

if (checkoutForm) {
  checkoutForm.addEventListener("submit", function (e) {
    e.preventDefault();

    const name = document.getElementById("name").value.trim();
    const phone = document.getElementById("phone").value.trim();
    const address = document.getElementById("address").value.trim();

    if (!name || !phone || !address) {
      alert("Please fill all details");
      return;
    }

    fetch("/create-order/")
      .then(res => res.json())
      .then(order => {

        const options = {
          key: "rzp_test_XXXXXXXXXX",
          amount: order.amount,
          currency: "INR",
          name: "Floret Hub",
          order_id: order.id,

          handler: function (response) {

            fetch("/verify-payment/", {
              method: "POST",
              headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": csrftoken
              },
              body: JSON.stringify({
                razorpay_order_id: response.razorpay_order_id,
                razorpay_payment_id: response.razorpay_payment_id,
                razorpay_signature: response.razorpay_signature,
                user_id: USER_ID,
                amount: TOTAL_AMOUNT,
                address: document.getElementById("address").value
              })
            })
            .then(res => res.json())
            .then(data => {
              if (data.status === "success") {
                window.location.href = "/success/";
              } else {
                alert("Payment verification failed");
              }
            });

          }
        };

        const rzp = new Razorpay(options);
        rzp.open();

      })
      .catch(err => {
        console.error("Order creation failed:", err);
        alert("Unable to start payment");
      });

  });
}

// ===== ORDER SUCCESS PAGE =====
const orderData = JSON.parse(localStorage.getItem("lastOrder"));

if (orderData && document.getElementById("order-items")) {
  document.getElementById("customer-name").innerText = orderData.name;

  let total = 0;
  let html = "";

  orderData.items.forEach(item => {
    total += item.price * item.qty;
    html += `<p>${item.name} × ${item.qty}</p>`;
  });

  document.getElementById("order-items").innerHTML = html;
  document.getElementById("order-total").innerText = total;
}



function getCSRFToken() {
  let cookieValue = null;
  document.cookie.split(';').forEach(cookie => {
    cookie = cookie.trim();
    if (cookie.startsWith('csrftoken=')) {
      cookieValue = cookie.substring('csrftoken='.length);
    }
  });
  return cookieValue;
}
/* ================= LOGIN VALIDATION ================= */
function validateLogin() {
  const username = document.getElementById("loginUsername").value.trim();
  const password = document.getElementById("loginPassword").value.trim();
  const error = document.getElementById("loginError");

  error.innerText = "";

  // Username checks
  if (!username) {
    error.innerText = "Username is required";
    return false;
  }

  if (username.length < 3) {
    error.innerText = "Username must be at least 3 characters";
    return false;
  }

  // ⚠️ SOFT check only (warning style, not blocking)
  const namePattern = /^[A-Za-z\s]+$/;
  if (!namePattern.test(username)) {
    // DO NOT block login
    console.warn("Username format warning only");
  }

  // Password checks
  if (!password) {
    error.innerText = "Password is required";
    return false;
  }

  if (password.length < 6) {
    error.innerText = "Password must be at least 6 characters";
    return false;
  }

  // ✅ ALWAYS allow Django to authenticate
  return true;
}

// function validateLogin() {
//   const username = document.getElementById("loginUsername").value.trim();
//   const password = document.getElementById("loginPassword").value.trim();
//   const error = document.getElementById("loginError");

//   error.innerText = "";

//   // ❌ Do NOT over-validate login
//   if (!username || !password) {
//     error.innerText = "Username and password are required";
//     return false;
//   }

//   // ✅ IMPORTANT: do NOT block login further
//   return true;
// }


/* ================= SIGNUP VALIDATION ================= */
// function validateSignup() {
//   const username = document.getElementById("signupUsername").value.trim();
//   const email = document.getElementById("signupEmail").value.trim();
//   const password = document.getElementById("signupPassword").value.trim();
//   const confirm = document.getElementById("signupConfirm").value.trim();
//   const error = document.getElementById("signupError");

//   error.innerText = "";
//   const namePattern = /^[A-Za-z\s]+$/; 
//   const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
//   const passwordPattern = /^(?=.*\d).{6,}$/;

//   if (username.length < 3) {
//     error.innerText = "Username must be at least 3 characters";
//     return false;
//   }
//   if (!namePattern.test(username)) {
//     error.innerText = "Username must contain only letters";
//     return false;
//   }
//   if (!emailPattern.test(email)) {
//     error.innerText = "Enter a valid email address";
//     return false;
//   }
//   let phone = document.getElementById("signupPhone").value;

// if (!/^[0-9]{10}$/.test(phone)) {
//   document.getElementById("signupError").innerText =
//     "Enter valid 10-digit phone number";
//   return false;
// }

//   if (!passwordPattern.test(password)) {
//     error.innerText = "Password must be 6+ characters and include a number";
//     return false;
//   }

//   if (password !== confirm) {
//     error.innerText = "Passwords do not match";
//     return false;
//   }

//   return true; // allow form submit
// }
function validateSignup() {
  let valid = true;

  // CLEAR ALL ERRORS
  document.querySelectorAll(".field-error").forEach(e => e.innerText = "");

  const username = document.getElementById("signupUsername").value.trim();
  const email = document.getElementById("signupEmail").value.trim();
  const phone = document.getElementById("signupPhone").value.trim();
  const address = document.getElementById("signupAddress").value.trim();
  const dob = document.getElementById("signupDob").value;
  const password = document.getElementById("signupPassword").value.trim();
  const confirm = document.getElementById("signupConfirm").value.trim();

  const namePattern = /^[A-Za-z\s]+$/;
  const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  const passwordPattern = /^(?=.*\d).{6,}$/;

  // USERNAME
  if (username.length < 3) {
    document.getElementById("usernameError").innerText =
      "Minimum 3 characters required";
    valid = false;
  } else if (!namePattern.test(username)) {
    document.getElementById("usernameError").innerText =
      "Only letters allowed";
    valid = false;
  }

  // EMAIL
  if (!emailPattern.test(email)) {
    document.getElementById("emailError").innerText =
      "Enter valid email";
    valid = false;
  }

  // PHONE
  if (!/^[0-9]{10}$/.test(phone)) {
    document.getElementById("phoneError").innerText =
      "Enter valid 10-digit number";
    valid = false;
  }

  // ADDRESS
  if (address === "") {
    document.getElementById("addressError").innerText =
      "Address is required";
    valid = false;
  }

  // DOB
  if (!dob) {
    document.getElementById("dobError").innerText =
      "Date of birth required";
    valid = false;
  } else {
    const birthDate = new Date(dob);
    const today = new Date();

    if (birthDate >= today) {
      document.getElementById("dobError").innerText =
        "DOB must be in the past";
      valid = false;
    }
  }

  // PASSWORD
  if (!passwordPattern.test(password)) {
    document.getElementById("passwordError").innerText =
      "6+ chars & include number";
    valid = false;
  }

  // CONFIRM PASSWORD
  if (password !== confirm) {
    document.getElementById("confirmError").innerText =
      "Passwords do not match";
    valid = false;
  }

  return valid;
}

/* ================= SHOW / HIDE PASSWORD ================= */
function togglePassword(inputId, icon) {
  const input = document.getElementById(inputId);

  if (input.type === "password") {
    input.type = "text";
    icon.classList.replace("fa-eye", "fa-eye-slash");
  } else {
    input.type = "password";
    icon.classList.replace("fa-eye-slash", "fa-eye");
  }
}

document.addEventListener("DOMContentLoaded", function () {

  const cartCountEl = document.getElementById("cart-count");
  if (!cartCountEl) return;

  const cart = JSON.parse(localStorage.getItem("cart")) || [];

  let totalQty = 0;
  cart.forEach(item => {
    totalQty += item.quantity;
  });

  cartCountEl.innerText = totalQty;
});
document.addEventListener("DOMContentLoaded", function () {
  updateCartCount();
});
