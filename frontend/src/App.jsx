import { useEffect, useState } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [reviews, setReviews] = useState([]);

  // Fetch reviews from the backend when the page loads
  useEffect(() => {
    const fetchReviews = async () => {
      try {
        // Connect to your running local backend
        const response = await axios.get('http://127.0.0.1:8000/api/reviews');
        setReviews(response.data);
      } catch (error) {
        console.error("Error fetching reviews:", error);
      }
    };

    fetchReviews();
    // Refresh data every 5 seconds so new WhatsApp messages appear automatically
    const interval = setInterval(fetchReviews, 5000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="container">
      <header className="header">
        <h1>WhatsApp Product Reviews</h1>
        <p>Real-time feedback collected via Twilio</p>
      </header>

      <div className="review-list">
        {reviews.length === 0 ? (
          <p className="no-reviews">No reviews yet. Send a WhatsApp message to test!</p>
        ) : (
          <table>
            <thead>
              <tr>
                <th>ID</th>
                <th>User</th>
                <th>Product</th>
                <th>Review</th>
                <th>Time</th>
              </tr>
            </thead>
            <tbody>
              {reviews.map((review) => (
                <tr key={review.id}>
                  <td>#{review.id}</td>
                  <td><strong>{review.user_name}</strong></td>
                  <td className="product-tag">{review.product_name}</td>
                  <td>{review.product_review}</td>
                  <td>{new Date(review.created_at).toLocaleString()}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}

export default App;