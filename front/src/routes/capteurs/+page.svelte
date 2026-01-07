<script lang="ts">
	import { onMount, onDestroy } from 'svelte';

	interface DeviceData {
		deviceId: string;
		temperature: number;
		humidity: number;
		pressure?: number;
		battery: number;
		timestamp: number;
		location: string;
	}

	// Mapping des deviceId vers les lieux (7 stations)
	// Support des deux formats: esp32-01 et esp32_01
	const locations: Record<string, string> = {
		'esp32-01': 'Paris',
		esp32_01: 'Paris',
		'esp32-02': 'Lyon',
		esp32_02: 'Lyon',
		'esp32-03': 'Marseille',
		esp32_03: 'Marseille',
		'esp32-04': 'Toulouse',
		esp32_04: 'Toulouse',
		'esp32-05': 'Bordeaux',
		esp32_05: 'Bordeaux',
		'esp32-06': 'Nice',
		esp32_06: 'Nice',
		'esp32-07': 'Nantes',
		esp32_07: 'Nantes'
	};

	let devices: Map<string, DeviceData> = new Map();
	let ws: WebSocket | null = null;
	let connected = false;
	let lastMessage = '';

	// Temps max sans message avant de considérer offline (30 secondes)
	const OFFLINE_THRESHOLD = 30000;

	function isOnline(device: DeviceData): boolean {
		return Date.now() - device.timestamp < OFFLINE_THRESHOLD;
	}

	function connectWebSocket() {
		try {
			ws = new WebSocket('ws://localhost:8080/ws');

			ws.onopen = () => {
				console.log('✅ Connecté au WebSocket');
				connected = true;
			};

			ws.onmessage = (event) => {
				try {
					const data = JSON.parse(event.data);
					lastMessage = event.data;

					// Traiter uniquement les messages telemetry
					if (data.topic && data.topic.includes('telemetry')) {
						const payload = data.payload;
						let deviceId = payload.deviceId || data.topic.split('/')[1];

						// Normaliser le deviceId: remplacer _ par - pour éviter les doublons
						deviceId = deviceId.replace(/_/g, '-');

						// Créer ou mettre à jour les données du device
						devices.set(deviceId, {
							deviceId,
							temperature: payload.tempC || 0,
							humidity: payload.humPct || 0,
							pressure: payload.pressure,
							battery: payload.batteryPct || 0,
							timestamp: data.timestamp * 1000 || Date.now(),
							location: locations[deviceId] || deviceId
						});

						// Forcer la réactivité Svelte
						devices = devices;
					}
				} catch (e) {
					console.error('Erreur parsing message:', e);
				}
			};

			ws.onerror = (error) => {
				console.error('❌ Erreur WebSocket:', error);
				connected = false;
			};

			ws.onclose = () => {
				console.log('🔌 WebSocket fermé');
				connected = false;
				// Reconnexion automatique après 3 secondes
				setTimeout(connectWebSocket, 3000);
			};
		} catch (e) {
			console.error('Erreur connexion WebSocket:', e);
		}
	}

	onMount(() => {
		connectWebSocket();
	});

	onDestroy(() => {
		if (ws) {
			ws.close();
		}
	});

	// Calculer les moyennes
	$: avgTemp =
		devices.size > 0
			? Array.from(devices.values()).reduce((sum, d) => sum + d.temperature, 0) / devices.size
			: 0;
	$: avgHum =
		devices.size > 0
			? Array.from(devices.values()).reduce((sum, d) => sum + d.humidity, 0) / devices.size
			: 0;
</script>

<div class="app">
	<header>
		<h1>🌦️ Stations Météo IoT</h1>
		<div class="status">
			<span class="indicator {connected ? 'online' : 'offline'}"></span>
			{connected ? 'Connecté' : 'Déconnecté'}
		</div>
	</header>

	{#if devices.size === 0}
		<div class="empty-state">
			<p>
				{connected ? '📡 En attente des données météo...' : '⚠️ Connexion au bridge en cours...'}
			</p>
			<p class="hint">Assurez-vous que le bridge est lancé sur ws://localhost:8080/ws</p>
		</div>
	{:else}
		<div class="stats">
			<div class="stat-card">
				<div class="stat-label">Température moyenne</div>
				<div class="stat-value">{avgTemp.toFixed(1)}°C</div>
			</div>
			<div class="stat-card">
				<div class="stat-label">Humidité moyenne</div>
				<div class="stat-value">{avgHum.toFixed(1)}%</div>
			</div>
			<div class="stat-card">
				<div class="stat-label">Stations actives</div>
				<div class="stat-value">
					{Array.from(devices.values()).filter(isOnline).length}/{devices.size}
				</div>
			</div>
		</div>

		<div class="devices-grid">
			{#each Array.from(devices.values()) as device (device.deviceId)}
				{@const online = isOnline(device)}
				<div class="device-card {online ? 'online' : 'offline'}">
					<div class="device-header">
						<h3>{device.location}</h3>
						<span class="device-status">{online ? '🟢' : '🔴'}</span>
					</div>

					<div class="device-data">
						<div class="metric">
							<span class="icon">🌡️</span>
							<div>
								<div class="metric-value">{device.temperature.toFixed(1)}°C</div>
								<div class="metric-label">Température</div>
							</div>
						</div>

						<div class="metric">
							<span class="icon">💧</span>
							<div>
								<div class="metric-value">{device.humidity.toFixed(1)}%</div>
								<div class="metric-label">Humidité</div>
							</div>
						</div>

						{#if device.pressure}
							<div class="metric">
								<span class="icon">🎯</span>
								<div>
									<div class="metric-value">{device.pressure.toFixed(0)} hPa</div>
									<div class="metric-label">Pression</div>
								</div>
							</div>
						{/if}

						<div class="metric">
							<span class="icon">🔋</span>
							<div>
								<div class="metric-value">{device.battery}%</div>
								<div class="metric-label">Batterie</div>
							</div>
						</div>
					</div>

					<div class="device-footer">
						<small>{device.deviceId}</small>
						<small
							>{new Date(device.timestamp).toLocaleTimeString('fr-FR', {
								hour: '2-digit',
								minute: '2-digit',
								second: '2-digit'
							})}</small
						>
					</div>
				</div>
			{/each}
		</div>
	{/if}
</div>

<style>
	:global(body) {
		margin: 0;
		padding: 0;
		background: linear-gradient(135deg, #c1272d 0%, #006233 100%);
		font-family:
			system-ui,
			-apple-system,
			BlinkMacSystemFont,
			'Segoe UI',
			sans-serif;
		min-height: 100vh;
	}

	.app {
		padding: 2rem;
		max-width: 1400px;
		margin: 0 auto;
	}

	header {
		text-align: center;
		margin-bottom: 3rem;
	}

	h1 {
		color: white;
		font-size: 3rem;
		margin: 0 0 1rem 0;
		text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.2);
	}

	.status {
		color: white;
		font-size: 1.1rem;
		display: flex;
		align-items: center;
		justify-content: center;
		gap: 0.5rem;
	}

	.indicator {
		width: 12px;
		height: 12px;
		border-radius: 50%;
		display: inline-block;
	}

	.indicator.online {
		background-color: #10b981;
		box-shadow: 0 0 8px #10b981;
	}

	.indicator.offline {
		background-color: #ef4444;
		box-shadow: 0 0 8px #ef4444;
	}

	.empty-state {
		text-align: center;
		padding: 4rem 2rem;
		background: white;
		border-radius: 16px;
		box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
	}

	.empty-state p {
		font-size: 1.5rem;
		color: #333;
		margin: 1rem 0;
	}

	.hint {
		font-size: 1rem !important;
		color: #666 !important;
	}

	.stats {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
		gap: 1.5rem;
		margin-bottom: 2rem;
	}

	.stat-card {
		background: white;
		padding: 1.5rem;
		border-radius: 12px;
		box-shadow: 0 4px 16px rgba(0, 0, 0, 0.1);
		text-align: center;
	}

	.stat-label {
		color: #666;
		font-size: 0.9rem;
		margin-bottom: 0.5rem;
		text-transform: uppercase;
		letter-spacing: 0.5px;
	}

	.stat-value {
		color: #c1272d;
		font-size: 2rem;
		font-weight: bold;
	}

	.devices-grid {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
		gap: 1.5rem;
	}

	.device-card {
		background: white;
		border-radius: 16px;
		padding: 1.5rem;
		box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
		transition: all 0.3s ease;
		border: 3px solid transparent;
	}

	.device-card.online {
		border-color: #006233;
	}

	.device-card.offline {
		border-color: #c1272d;
		opacity: 0.7;
	}

	.device-card:hover {
		transform: translateY(-4px);
		box-shadow: 0 12px 48px rgba(0, 0, 0, 0.15);
	}

	.device-header {
		display: flex;
		justify-content: space-between;
		align-items: center;
		margin-bottom: 1.5rem;
		padding-bottom: 1rem;
		border-bottom: 2px solid #f0f0f0;
	}

	h3 {
		margin: 0;
		color: #333;
		font-size: 1.5rem;
	}

	.device-status {
		font-size: 1.5rem;
	}

	.device-data {
		display: grid;
		grid-template-columns: repeat(2, 1fr);
		gap: 1rem;
		margin-bottom: 1rem;
	}

	.metric {
		display: flex;
		align-items: center;
		gap: 0.75rem;
		padding: 0.75rem;
		background: #f8f9fa;
		border-radius: 8px;
	}

	.icon {
		font-size: 1.5rem;
	}

	.metric-value {
		font-size: 1.3rem;
		font-weight: bold;
		color: #c1272d;
	}

	.metric-label {
		font-size: 0.75rem;
		color: #666;
		text-transform: uppercase;
		letter-spacing: 0.5px;
	}

	.device-footer {
		display: flex;
		justify-content: space-between;
		padding-top: 1rem;
		border-top: 2px solid #f0f0f0;
		color: #999;
		font-size: 0.85rem;
	}
</style>
