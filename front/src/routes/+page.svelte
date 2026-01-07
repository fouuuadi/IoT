<script lang="ts">
	import { goto } from '$app/navigation';
</script>

<div class="landing">
	<div class="hero-section">
		<div class="overlay"></div>
		<div class="hero-content">
			<div class="logo-container">
				<svg width="80" height="80" viewBox="0 0 100 100" fill="none">
					<circle cx="50" cy="50" r="45" stroke="white" stroke-width="4" />
					<path d="M50 20 L50 50 L70 70" stroke="white" stroke-width="4" stroke-linecap="round" />
					<circle cx="50" cy="50" r="5" fill="white" />
				</svg>
				<h1 class="logo-text">IoT Weather</h1>
			</div>

			<div class="hero-text">
				<h2>Système de surveillance météorologique en temps réel</h2>
				<p class="tagline">
					Collecte et visualisation de données depuis 7 stations ESP32 via MQTT et WebSocket
				</p>
			</div>

			<button class="cta-primary" on:click={() => goto('/capteurs')}> Accéder au dashboard </button>

			<div class="stats-row">
				<div class="stat-item">
					<div class="stat-number">7</div>
					<div class="stat-label">Stations ESP32</div>
				</div>
				<div class="stat-item">
					<div class="stat-number">3</div>
					<div class="stat-label">Métriques</div>
				</div>
				<div class="stat-item">
					<div class="stat-number">24/7</div>
					<div class="stat-label">Disponibilité</div>
				</div>
			</div>
		</div>
	</div>

	<div class="content-section">
		<div class="container">
			<div class="section-header">
				<h3>À propos du projet</h3>
				<p class="section-subtitle">
					Un système IoT complet pour la surveillance météorologique en temps réel
				</p>
			</div>

			<div class="description-box">
				<p>
					Ce projet implémente un système de monitoring IoT développé avec <strong>Flask</strong>
					et <strong>SvelteKit</strong>, permettant la collecte et la visualisation de données
					météorologiques en temps réel depuis 7 stations ESP32.
				</p>
				<p>
					Les données sont transmises via le protocole <strong>MQTT</strong> vers un bridge Python qui
					expose les informations en WebSocket pour une interface web réactive et moderne.
				</p>
			</div>

			<div class="features-grid">
				<div class="feature-card">
					<h4>Température</h4>
					<p>Mesure précise en temps réel avec historique des variations</p>
				</div>
				<div class="feature-card">
					<h4>Humidité</h4>
					<p>Suivi du taux d'humidité en pourcentage pour chaque station</p>
				</div>
				<div class="feature-card">
					<h4>Graphiques interactifs</h4>
					<p>Visualisation dynamique avec Chart.js</p>
				</div>
				<div class="feature-card">
					<h4>Monitoring batterie</h4>
					<p>Suivi de l'état de charge des capteurs ESP32</p>
				</div>
			</div>

			<div class="tech-section">
				<h4>Technologies utilisées</h4>
				<div class="tech-tags">
					<span class="tech-tag">Python</span>
					<span class="tech-tag">Flask</span>
					<span class="tech-tag">Svelte</span>
					<span class="tech-tag">TypeScript</span>
					<span class="tech-tag">MQTT</span>
					<span class="tech-tag">WebSocket</span>
					<span class="tech-tag">ESP32</span>
					<span class="tech-tag">Chart.js</span>
				</div>
			</div>

			<div class="architecture-section">
				<h4>Architecture du système</h4>
				<div class="architecture-flow">
					<div class="flow-step">ESP32 Sensors</div>
					<div class="flow-arrow">→</div>
					<div class="flow-step">MQTT Broker</div>
					<div class="flow-arrow">→</div>
					<div class="flow-step">Flask Bridge</div>
					<div class="flow-arrow">→</div>
					<div class="flow-step">WebSocket</div>
					<div class="flow-arrow">→</div>
					<div class="flow-step">Svelte UI</div>
				</div>
			</div>

			<div class="cta-section">
				<h3>Découvrez le système en action</h3>
				<div class="cta-buttons">
					<button class="btn-primary" on:click={() => goto('/capteurs')}> Vue d'ensemble </button>
					<button class="btn-secondary" on:click={() => goto('/graphiques')}>
						Graphiques détaillés
					</button>
				</div>
			</div>
		</div>
	</div>

	<footer class="footer">
		<div class="container">
			<div class="footer-content">
				<div class="footer-left">
					<p>© 2026 IoT Weather Station</p>
				</div>
				<div class="footer-right">
					<p>Développé par Fouad Lamnaouar</p>
				</div>
			</div>
		</div>
	</footer>
</div>

<style>
	.landing {
		min-height: 100vh;
		background: #ffffff;
	}

	.hero-section {
		position: relative;
		height: 100vh;
		background: linear-gradient(135deg, #c1272d 0%, #006233 100%);
		display: flex;
		align-items: center;
		justify-content: center;
		overflow: hidden;
	}

	.overlay {
		position: absolute;
		top: 0;
		left: 0;
		right: 0;
		bottom: 0;
		background: radial-gradient(circle at 30% 50%, rgba(255, 255, 255, 0.1) 0%, transparent 50%);
	}

	.hero-content {
		position: relative;
		z-index: 2;
		text-align: center;
		color: white;
		max-width: 800px;
		padding: 2rem;
	}

	.logo-container {
		display: flex;
		align-items: center;
		justify-content: center;
		gap: 1rem;
		margin-bottom: 3rem;
		animation: fadeInDown 0.8s ease;
	}

	.logo-text {
		font-size: 3rem;
		font-weight: 300;
		letter-spacing: 2px;
		margin: 0;
	}

	.hero-text {
		margin-bottom: 3rem;
		animation: fadeInUp 1s ease;
	}

	.hero-text h2 {
		font-size: 2.5rem;
		font-weight: 400;
		margin-bottom: 1rem;
		line-height: 1.3;
	}

	.tagline {
		font-size: 1.2rem;
		opacity: 0.9;
		font-weight: 300;
		line-height: 1.6;
	}

	.cta-primary {
		padding: 1.2rem 3rem;
		font-size: 1.1rem;
		background: white;
		color: #c1272d;
		border: none;
		border-radius: 50px;
		cursor: pointer;
		font-weight: 600;
		transition: all 0.3s ease;
		margin-bottom: 4rem;
		letter-spacing: 0.5px;
	}

	.cta-primary:hover {
		transform: translateY(-3px);
		box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
	}

	.stats-row {
		display: flex;
		justify-content: center;
		gap: 4rem;
		animation: fadeIn 1.2s ease;
	}

	.stat-item {
		text-align: center;
	}

	.stat-number {
		font-size: 3rem;
		font-weight: 600;
		margin-bottom: 0.5rem;
	}

	.stat-label {
		font-size: 0.9rem;
		opacity: 0.8;
		text-transform: uppercase;
		letter-spacing: 1px;
		font-weight: 300;
	}

	.content-section {
		padding: 5rem 2rem;
		background: #f8f9fa;
	}

	.container {
		max-width: 1200px;
		margin: 0 auto;
	}

	.section-header {
		text-align: center;
		margin-bottom: 3rem;
	}

	.section-header h3 {
		font-size: 2.5rem;
		color: #2c3e50;
		margin-bottom: 1rem;
		font-weight: 400;
	}

	.section-subtitle {
		font-size: 1.2rem;
		color: #666;
		font-weight: 300;
	}

	.description-box {
		background: white;
		padding: 3rem;
		border-radius: 12px;
		box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
		margin-bottom: 4rem;
		line-height: 1.8;
		color: #444;
	}

	.description-box p {
		margin-bottom: 1.5rem;
		font-size: 1.1rem;
	}

	.description-box strong {
		color: #c1272d;
		font-weight: 600;
	}

	.features-grid {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
		gap: 2rem;
		margin-bottom: 4rem;
	}

	.feature-card {
		background: white;
		padding: 2rem;
		border-radius: 12px;
		box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
		transition: all 0.3s ease;
		border-left: 4px solid #c1272d;
	}

	.feature-card:hover {
		transform: translateY(-5px);
		box-shadow: 0 5px 20px rgba(0, 0, 0, 0.1);
	}

	.feature-card h4 {
		color: #2c3e50;
		margin-bottom: 0.5rem;
		font-size: 1.3rem;
		font-weight: 600;
	}

	.feature-card p {
		color: #666;
		line-height: 1.6;
		font-size: 1rem;
	}

	.tech-section {
		background: white;
		padding: 3rem;
		border-radius: 12px;
		box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
		margin-bottom: 4rem;
		text-align: center;
	}

	.tech-section h4 {
		color: #2c3e50;
		font-size: 1.8rem;
		margin-bottom: 2rem;
		font-weight: 400;
	}

	.tech-tags {
		display: flex;
		flex-wrap: wrap;
		gap: 1rem;
		justify-content: center;
	}

	.tech-tag {
		background: #f0f0f0;
		padding: 0.8rem 1.5rem;
		border-radius: 50px;
		color: #333;
		font-weight: 500;
		transition: all 0.2s ease;
		border: 2px solid transparent;
	}

	.tech-tag:hover {
		background: #c1272d;
		color: white;
		border-color: #c1272d;
	}

	.architecture-section {
		background: white;
		padding: 3rem;
		border-radius: 12px;
		box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
		margin-bottom: 4rem;
	}

	.architecture-section h4 {
		color: #2c3e50;
		font-size: 1.8rem;
		margin-bottom: 2rem;
		text-align: center;
		font-weight: 400;
	}

	.architecture-flow {
		display: flex;
		justify-content: center;
		align-items: center;
		gap: 1rem;
		flex-wrap: wrap;
	}

	.flow-step {
		background: #f8f9fa;
		padding: 1rem 2rem;
		border-radius: 8px;
		color: #2c3e50;
		font-weight: 500;
		border: 2px solid #e0e0e0;
		min-width: 140px;
		text-align: center;
	}

	.flow-arrow {
		color: #c1272d;
		font-size: 1.5rem;
		font-weight: bold;
	}

	.cta-section {
		text-align: center;
		padding: 4rem 2rem;
		background: linear-gradient(135deg, #c1272d 0%, #006233 100%);
		border-radius: 12px;
		color: white;
	}

	.cta-section h3 {
		font-size: 2rem;
		margin-bottom: 2rem;
		font-weight: 400;
	}

	.cta-buttons {
		display: flex;
		gap: 1.5rem;
		justify-content: center;
		flex-wrap: wrap;
	}

	.btn-primary,
	.btn-secondary {
		padding: 1rem 2.5rem;
		font-size: 1rem;
		border: none;
		border-radius: 50px;
		cursor: pointer;
		font-weight: 600;
		transition: all 0.3s ease;
		letter-spacing: 0.5px;
	}

	.btn-primary {
		background: white;
		color: #c1272d;
	}

	.btn-primary:hover {
		transform: translateY(-3px);
		box-shadow: 0 5px 20px rgba(0, 0, 0, 0.3);
	}

	.btn-secondary {
		background: transparent;
		color: white;
		border: 2px solid white;
	}

	.btn-secondary:hover {
		background: white;
		color: #006233;
	}

	.footer {
		background: #2c3e50;
		color: white;
		padding: 2rem;
	}

	.footer-content {
		display: flex;
		justify-content: space-between;
		align-items: center;
		flex-wrap: wrap;
		gap: 1rem;
	}

	.footer-content p {
		margin: 0;
		font-size: 0.9rem;
		opacity: 0.8;
	}

	@keyframes fadeInDown {
		from {
			opacity: 0;
			transform: translateY(-30px);
		}
		to {
			opacity: 1;
			transform: translateY(0);
		}
	}

	@keyframes fadeInUp {
		from {
			opacity: 0;
			transform: translateY(30px);
		}
		to {
			opacity: 1;
			transform: translateY(0);
		}
	}

	@keyframes fadeIn {
		from {
			opacity: 0;
		}
		to {
			opacity: 1;
		}
	}

	@media (max-width: 768px) {
		.logo-text {
			font-size: 2rem;
		}

		.hero-text h2 {
			font-size: 1.8rem;
		}

		.stats-row {
			flex-direction: column;
			gap: 2rem;
		}

		.architecture-flow {
			flex-direction: column;
		}

		.flow-arrow {
			transform: rotate(90deg);
		}
	}
</style>
