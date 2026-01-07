<script lang="ts">
	import { onMount, onDestroy } from 'svelte';
	import { Chart, registerables } from 'chart.js';

	Chart.register(...registerables);

	interface DataPoint {
		timestamp: number;
		tempC: number;
		humPct: number;
		batteryPct: number;
	}

	interface DeviceHistory {
		deviceId: string;
		location: string;
		history: DataPoint[];
		lastUpdate: number;
	}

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

	let devices: Map<string, DeviceHistory> = new Map();
	let ws: WebSocket | null = null;
	let connected = false;
	let selectedDevice: string = '';
	const MAX_HISTORY = 50;

	let tempChartCanvas: HTMLCanvasElement;
	let humChartCanvas: HTMLCanvasElement;
	let batteryChartCanvas: HTMLCanvasElement;
	let tempChart: Chart | null = null;
	let humChart: Chart | null = null;
	let batteryChart: Chart | null = null;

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

					if (data.topic && data.topic.includes('telemetry')) {
						const payload = data.payload;
						let deviceId = payload.deviceId || data.topic.split('/')[1];
						deviceId = deviceId.replace(/_/g, '-');

						const dataPoint: DataPoint = {
							timestamp: Date.now(),
							tempC: payload.tempC || 0,
							humPct: payload.humPct || 0,
							batteryPct: payload.batteryPct || 0
						};

						if (!devices.has(deviceId)) {
							devices.set(deviceId, {
								deviceId,
								location: locations[deviceId] || deviceId,
								history: [],
								lastUpdate: Date.now()
							});
						}

						const device = devices.get(deviceId)!;
						device.history.push(dataPoint);

						if (device.history.length > MAX_HISTORY) {
							device.history = device.history.slice(-MAX_HISTORY);
						}

						device.lastUpdate = Date.now();
						devices = devices;

						if (!selectedDevice && devices.size > 0) {
							selectedDevice = Array.from(devices.keys())[0];
						}

						if (deviceId === selectedDevice) {
							updateCharts();
						}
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
				setTimeout(connectWebSocket, 3000);
			};
		} catch (e) {
			console.error('Erreur connexion WebSocket:', e);
		}
	}

	function createCharts() {
		const commonOptions = {
			responsive: true,
			maintainAspectRatio: false,
			animation: {
				duration: 750,
				easing: 'easeInOutQuart'
			},
			plugins: {
				legend: {
					display: true,
					position: 'top' as const,
					labels: {
						font: {
							size: 14,
							family: "'Segoe UI', system-ui, sans-serif"
						},
						padding: 15,
						usePointStyle: true
					}
				},
				tooltip: {
					backgroundColor: 'rgba(0, 0, 0, 0.8)',
					padding: 12,
					titleFont: {
						size: 14
					},
					bodyFont: {
						size: 13
					},
					cornerRadius: 8
				}
			},
			scales: {
				y: {
					beginAtZero: false,
					grid: {
						color: 'rgba(0, 0, 0, 0.05)',
						lineWidth: 1
					},
					ticks: {
						font: {
							size: 12
						},
						padding: 8
					}
				},
				x: {
					grid: {
						display: false
					},
					ticks: {
						font: {
							size: 11
						},
						maxRotation: 0,
						autoSkip: true,
						maxTicksLimit: 10
					}
				}
			}
		};

		if (tempChartCanvas && !tempChart) {
			tempChart = new Chart(tempChartCanvas, {
				type: 'line',
				data: {
					labels: [],
					datasets: [
						{
							label: 'Température (°C)',
							data: [],
							borderColor: '#c1272d',
							backgroundColor: 'rgba(193, 39, 45, 0.1)',
							tension: 0.4,
							fill: true,
							borderWidth: 2,
							pointRadius: 3,
							pointHoverRadius: 5,
							pointBackgroundColor: '#c1272d',
							pointBorderColor: '#fff',
							pointBorderWidth: 2
						}
					]
				},
				options: commonOptions
			});
		}

		if (humChartCanvas && !humChart) {
			humChart = new Chart(humChartCanvas, {
				type: 'line',
				data: {
					labels: [],
					datasets: [
						{
							label: 'Humidité (%)',
							data: [],
							borderColor: '#006233',
							backgroundColor: 'rgba(0, 98, 51, 0.1)',
							tension: 0.4,
							fill: true,
							borderWidth: 2,
							pointRadius: 3,
							pointHoverRadius: 5,
							pointBackgroundColor: '#006233',
							pointBorderColor: '#fff',
							pointBorderWidth: 2
						}
					]
				},
				options: {
					...commonOptions,
					scales: {
						...commonOptions.scales,
						y: {
							...commonOptions.scales.y,
							max: 100,
							min: 0
						}
					}
				}
			});
		}

		if (batteryChartCanvas && !batteryChart) {
			batteryChart = new Chart(batteryChartCanvas, {
				type: 'line',
				data: {
					labels: [],
					datasets: [
						{
							label: 'Batterie (%)',
							data: [],
							borderColor: '#f39c12',
							backgroundColor: 'rgba(243, 156, 18, 0.1)',
							tension: 0.4,
							fill: true,
							borderWidth: 2,
							pointRadius: 3,
							pointHoverRadius: 5,
							pointBackgroundColor: '#f39c12',
							pointBorderColor: '#fff',
							pointBorderWidth: 2
						}
					]
				},
				options: {
					...commonOptions,
					scales: {
						...commonOptions.scales,
						y: {
							...commonOptions.scales.y,
							max: 100,
							min: 0
						}
					}
				}
			});
		}
	}

	function updateCharts() {
		const deviceData = devices.get(selectedDevice);
		if (!deviceData || deviceData.history.length === 0) return;

		const labels = deviceData.history.map((d, i) => {
			const date = new Date(d.timestamp);
			return date.toLocaleTimeString('fr-FR', {
				hour: '2-digit',
				minute: '2-digit',
				second: '2-digit'
			});
		});
		const tempData = deviceData.history.map((d) => d.tempC);
		const humData = deviceData.history.map((d) => d.humPct);
		const batteryData = deviceData.history.map((d) => d.batteryPct);

		if (tempChart) {
			tempChart.data.labels = labels;
			tempChart.data.datasets[0].data = tempData;
			tempChart.update('active');
		}

		if (humChart) {
			humChart.data.labels = labels;
			humChart.data.datasets[0].data = humData;
			humChart.update('active');
		}

		if (batteryChart) {
			batteryChart.data.labels = labels;
			batteryChart.data.datasets[0].data = batteryData;
			batteryChart.update('active');
		}
	}

	onMount(() => {
		connectWebSocket();
	});

	$: if (
		tempChartCanvas &&
		humChartCanvas &&
		batteryChartCanvas &&
		!tempChart &&
		!humChart &&
		!batteryChart
	) {
		createCharts();
	}

	onDestroy(() => {
		if (ws) {
			ws.close();
		}
		if (tempChart) {
			tempChart.destroy();
		}
		if (humChart) {
			humChart.destroy();
		}
		if (batteryChart) {
			batteryChart.destroy();
		}
	});

	$: if (selectedDevice && devices.size > 0 && tempChart && humChart && batteryChart) {
		updateCharts();
	}

	$: selectedDeviceData = selectedDevice ? devices.get(selectedDevice) : null;
	$: currentTemp = selectedDeviceData?.history[selectedDeviceData.history.length - 1]?.tempC || 0;
	$: currentHum = selectedDeviceData?.history[selectedDeviceData.history.length - 1]?.humPct || 0;
	$: currentBattery =
		selectedDeviceData?.history[selectedDeviceData.history.length - 1]?.batteryPct || 0;
	$: avgTemp = selectedDeviceData
		? selectedDeviceData.history.reduce((sum, d) => sum + d.tempC, 0) /
			selectedDeviceData.history.length
		: 0;
	$: avgHum = selectedDeviceData
		? selectedDeviceData.history.reduce((sum, d) => sum + d.humPct, 0) /
			selectedDeviceData.history.length
		: 0;
</script>

<div class="page">
	<div class="header">
		<h1>Graphiques détaillés</h1>
		<p class="subtitle">Visualisation en temps réel des données météorologiques</p>
	</div>

	{#if !connected}
		<div class="alert alert-warning">Connexion au bridge en cours...</div>
	{:else if devices.size === 0}
		<div class="alert alert-info">En attente des données...</div>
	{:else}
		<div class="controls">
			<label for="device-select">Sélectionner un capteur</label>
			<select id="device-select" bind:value={selectedDevice} on:change={updateCharts}>
				{#each Array.from(devices.values()) as device}
					<option value={device.deviceId}>
						{device.location} ({device.deviceId})
					</option>
				{/each}
			</select>
		</div>

		{#if selectedDeviceData && selectedDeviceData.history.length > 0}
			<div class="stats-grid">
				<div class="stat-card temp-card">
					<div class="stat-label">Température actuelle</div>
					<div class="stat-value">{currentTemp.toFixed(1)}°C</div>
				</div>
				<div class="stat-card hum-card">
					<div class="stat-label">Humidité actuelle</div>
					<div class="stat-value">{currentHum.toFixed(1)}%</div>
				</div>
				<div class="stat-card battery-card">
					<div class="stat-label">Batterie</div>
					<div class="stat-value">{currentBattery}%</div>
				</div>
				<div class="stat-card">
					<div class="stat-label">Température moyenne</div>
					<div class="stat-value">{avgTemp.toFixed(1)}°C</div>
				</div>
				<div class="stat-card">
					<div class="stat-label">Humidité moyenne</div>
					<div class="stat-value">{avgHum.toFixed(1)}%</div>
				</div>
				<div class="stat-card">
					<div class="stat-label">Points de données</div>
					<div class="stat-value">{selectedDeviceData.history.length}</div>
				</div>
			</div>

			<div class="charts-container">
				<div class="chart-box">
					<h3>Température - {selectedDeviceData.location}</h3>
					<div class="chart-wrapper">
						<canvas bind:this={tempChartCanvas}></canvas>
					</div>
				</div>

				<div class="chart-box">
					<h3>Humidité - {selectedDeviceData.location}</h3>
					<div class="chart-wrapper">
						<canvas bind:this={humChartCanvas}></canvas>
					</div>
				</div>

				<div class="chart-box">
					<h3>Batterie - {selectedDeviceData.location}</h3>
					<div class="chart-wrapper">
						<canvas bind:this={batteryChartCanvas}></canvas>
					</div>
				</div>
			</div>
		{:else}
			<div class="alert alert-info">En attente de plus de données...</div>
		{/if}
	{/if}
</div>

<style>
	.page {
		padding: 2rem;
		max-width: 1600px;
		margin: 0 auto;
		background: #f5f7fa;
		min-height: 100vh;
	}

	.header {
		margin-bottom: 3rem;
		text-align: center;
	}

	h1 {
		color: #2c3e50;
		font-size: 2.5rem;
		margin-bottom: 0.5rem;
		font-weight: 400;
	}

	.subtitle {
		color: #666;
		font-size: 1.1rem;
		font-weight: 300;
	}

	.alert {
		padding: 1.5rem;
		border-radius: 8px;
		text-align: center;
		font-size: 1.1rem;
	}

	.alert-warning {
		background: #fff3cd;
		color: #856404;
		border: 1px solid #ffeaa7;
	}

	.alert-info {
		background: #d1ecf1;
		color: #0c5460;
		border: 1px solid #bee5eb;
	}

	.controls {
		background: white;
		padding: 1.5rem;
		border-radius: 12px;
		box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
		margin-bottom: 2rem;
		display: flex;
		align-items: center;
		gap: 1rem;
	}

	label {
		font-weight: 600;
		color: #2c3e50;
		font-size: 1rem;
	}

	select {
		padding: 0.75rem 1.5rem;
		font-size: 1rem;
		border: 2px solid #e0e0e0;
		border-radius: 8px;
		background: white;
		cursor: pointer;
		min-width: 300px;
		transition: border-color 0.2s ease;
	}

	select:focus {
		outline: none;
		border-color: #c1272d;
	}

	.stats-grid {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
		gap: 1.5rem;
		margin-bottom: 2rem;
	}

	.stat-card {
		background: white;
		padding: 1.5rem;
		border-radius: 12px;
		box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
		text-align: center;
		border-left: 4px solid #c1272d;
		transition: transform 0.2s ease;
	}

	.stat-card:hover {
		transform: translateY(-3px);
		box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
	}

	.temp-card {
		border-left-color: #c1272d;
	}

	.hum-card {
		border-left-color: #006233;
	}

	.battery-card {
		border-left-color: #f39c12;
	}

	.stat-label {
		color: #666;
		font-size: 0.85rem;
		margin-bottom: 0.75rem;
		text-transform: uppercase;
		letter-spacing: 0.5px;
		font-weight: 500;
	}

	.stat-value {
		color: #2c3e50;
		font-size: 2rem;
		font-weight: 600;
	}

	.charts-container {
		display: grid;
		gap: 2rem;
	}

	.chart-box {
		background: white;
		padding: 2rem;
		border-radius: 12px;
		box-shadow: 0 2px 10px rgba(0, 0, 0, 0.08);
		transition: box-shadow 0.3s ease;
	}

	.chart-box:hover {
		box-shadow: 0 4px 20px rgba(0, 0, 0, 0.12);
	}

	h3 {
		margin-top: 0;
		margin-bottom: 1.5rem;
		color: #2c3e50;
		font-size: 1.3rem;
		font-weight: 600;
		border-bottom: 2px solid #f0f0f0;
		padding-bottom: 0.75rem;
	}

	.chart-wrapper {
		position: relative;
		height: 400px;
	}

	@media (max-width: 768px) {
		.controls {
			flex-direction: column;
			align-items: stretch;
		}

		select {
			min-width: 100%;
		}

		.chart-wrapper {
			height: 300px;
		}
	}
</style>
