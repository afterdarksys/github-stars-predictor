document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('prediction-form');
    const formCard = document.querySelector('.form-card');
    const resultCard = document.getElementById('result-container');
    const resetBtn = document.getElementById('reset-btn');
    
    // UI Elements
    const submitBtn = document.getElementById('submit-btn');
    const btnText = submitBtn.querySelector('.btn-text');
    const loader = submitBtn.querySelector('.loader');
    
    const predictedStarsEl = document.getElementById('predicted-stars');
    const baselineStarsEl = document.getElementById('baseline-stars');
    const aiMultiplierEl = document.getElementById('ai-multiplier');
    const explanationTextEl = document.getElementById('explanation-text');
    const aiStatusBadge = document.getElementById('ai-status');

    // Number animation function
    const animateValue = (obj, start, end, duration) => {
        let startTimestamp = null;
        const step = (timestamp) => {
            if (!startTimestamp) startTimestamp = timestamp;
            const progress = Math.min((timestamp - startTimestamp) / duration, 1);
            obj.innerHTML = Math.floor(progress * (end - start) + start).toLocaleString();
            if (progress < 1) {
                window.requestAnimationFrame(step);
            }
        };
        window.requestAnimationFrame(step);
    };

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        // 1. Gather Data
        const name = document.getElementById('repo-name').value;
        const description = document.getElementById('repo-desc').value;
        const topicsStr = document.getElementById('repo-topics').value;
        const has_readme = document.getElementById('repo-readme').checked;
        
        const topics = topicsStr.split(',').map(t => t.trim()).filter(t => t);
        
        const payload = {
            name,
            description,
            topics,
            has_readme
        };
        
        // 2. Set Loading State
        btnText.classList.add('hidden');
        loader.classList.remove('hidden');
        submitBtn.disabled = true;
        
        try {
            // 3. Make API Call
            // Adjust the URL if backend is hosted elsewhere
            const response = await fetch('http://localhost:8000/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(payload)
            });
            
            if (!response.ok) {
                throw new Error('Network response was not ok');
            }
            
            const data = await response.json();
            
            // 4. Update UI with Results
            baselineStarsEl.textContent = data.baseline_stars.toLocaleString();
            aiMultiplierEl.textContent = data.ai_multiplier.toFixed(2) + 'x';
            explanationTextEl.textContent = data.explanation;
            
            if (data.ai_used) {
                aiStatusBadge.textContent = 'Live AI';
                aiStatusBadge.style.background = 'rgba(56, 189, 248, 0.3)';
                aiStatusBadge.style.color = 'var(--accent-glow)';
            } else {
                aiStatusBadge.textContent = 'Simulated';
                aiStatusBadge.style.background = 'rgba(148, 163, 184, 0.3)';
                aiStatusBadge.style.color = 'var(--text-secondary)';
            }
            
            // Switch Cards
            formCard.classList.add('hidden');
            setTimeout(() => {
                formCard.style.display = 'none';
                resultCard.style.display = 'block';
                // Trigger reflow
                void resultCard.offsetWidth;
                resultCard.classList.remove('hidden');
                
                // Animate the big stars number
                animateValue(predictedStarsEl, 0, data.predicted_stars, 1500);
            }, 300);
            
        } catch (error) {
            console.error('Error:', error);
            alert('Failed to get prediction. Ensure backend is running.');
        } finally {
            // Reset Loading State
            btnText.classList.remove('hidden');
            loader.classList.add('hidden');
            submitBtn.disabled = false;
        }
    });
    
    resetBtn.addEventListener('click', () => {
        resultCard.classList.add('hidden');
        setTimeout(() => {
            resultCard.style.display = 'none';
            formCard.style.display = 'block';
            void formCard.offsetWidth;
            formCard.classList.remove('hidden');
            
            // Reset form (optional)
            // form.reset();
        }, 300);
    });
});
