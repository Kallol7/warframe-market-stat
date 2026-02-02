import requests
import matplotlib.pyplot as plt
from datetime import datetime
import numpy as np

def fetch_item_statistics(item_name):
    """Fetch statistics for a specific item from Warframe Market API"""
    url = f"https://api.warframe.market/v1/items/{item_name}/statistics"
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data for {item_name}: {e}")
        return None

def extract_rank_data(statistics_data):
    """Extract and organize data by mod_rank from 48hours statistics"""
    if not statistics_data or 'payload' not in statistics_data:
        return {}
    
    closed_48h = statistics_data['payload']['statistics_closed'].get('48hours', [])
    
    # Group data by mod_rank
    rank_data = {}
    for entry in closed_48h:
        rank = entry.get('mod_rank', 0)
        if rank not in rank_data:
            rank_data[rank] = []
        rank_data[rank].append(entry)
    
    # Sort each rank's data by datetime
    for rank in rank_data:
        rank_data[rank].sort(key=lambda x: x['datetime'])
    
    return rank_data

def plot_item_charts(item_name, rank_data):
    """Create charts for each rank of an item"""
    if not rank_data:
        print(f"No data available for {item_name}")
        return
    
    # Get all ranks and sort them
    ranks = sorted(rank_data.keys())
    
    if not ranks:
        print(f"No rank data for {item_name}")
        return
    
    # Create figure with subplots (2 charts per rank: rank_min and rank_max)
    rank_min = ranks[0]
    rank_max = ranks[-1]
    
    fig, axes = plt.subplots(1, 2, figsize=(16, 5))
    fig.suptitle(f'{item_name.replace("_", " ").title()} - 48 Hour Statistics', fontsize=16, fontweight='bold')
    
    # Plot for minimum rank (left)
    if rank_min in rank_data:
        plot_rank_chart(axes[0], rank_data[rank_min], f'Rank {rank_min}')
    
    # Plot for maximum rank (right)
    if rank_max in rank_data and rank_max != rank_min:
        plot_rank_chart(axes[1], rank_data[rank_max], f'Rank {rank_max}')
    elif rank_max == rank_min:
        # If only one rank, hide the second subplot
        axes[1].axis('off')
    
    plt.tight_layout()
    return fig

def plot_rank_chart(ax, data, title):
    """Plot median and Donchian channel for a specific rank"""
    if not data:
        ax.text(0.5, 0.5, 'No data', ha='center', va='center')
        ax.set_title(title)
        return
    
    datetimes = [datetime.fromisoformat(entry['datetime'].replace('+00:00', '')) for entry in data]
    medians = [entry.get('median', 0) for entry in data]
    donch_tops = [entry.get('donch_top', 0) for entry in data]
    donch_bots = [entry.get('donch_bot', 0) for entry in data]
    
    # Create x-axis as numeric indices for better plotting
    x = np.arange(len(datetimes))
    
    # Plot Donchian channel (shaded area)
    ax.fill_between(x, donch_bots, donch_tops, alpha=0.2, color='gray', label='Donchian Channel')
    
    # Plot Donchian top and bottom lines
    ax.plot(x, donch_tops, 'r--', alpha=0.5, linewidth=1, label='Donch Top')
    ax.plot(x, donch_bots, 'g--', alpha=0.5, linewidth=1, label='Donch Bottom')
    
    # Plot median line (main line)
    ax.plot(x, medians, 'b-', linewidth=2, label='Median Price')
    ax.scatter(x, medians, color='blue', s=20, zorder=5)
    
    # Formatting
    ax.set_title(title, fontweight='bold')
    ax.set_xlabel('Time (48h period)')
    ax.set_ylabel('Price (Platinum)')
    ax.grid(True, alpha=0.3)
    ax.legend(loc='upper right', fontsize=8)
    
    # Format x-axis with some datetime labels
    if len(datetimes) > 0:
        # Show labels at start, middle, and end
        tick_positions = [0, len(datetimes)//2, len(datetimes)-1] if len(datetimes) > 2 else [0, len(datetimes)-1]
        tick_positions = [i for i in tick_positions if i < len(datetimes)]
        ax.set_xticks(tick_positions)
        ax.set_xticklabels([datetimes[i].strftime('%b %d, %H:%M') for i in tick_positions], rotation=45, ha='right')
    
    # Set dark background style similar to the image
    ax.set_facecolor('#1a1a1a')
    ax.spines['bottom'].set_color('gray')
    ax.spines['top'].set_color('gray')
    ax.spines['left'].set_color('gray')
    ax.spines['right'].set_color('gray')
    ax.tick_params(colors='gray')
    ax.xaxis.label.set_color('gray')
    ax.yaxis.label.set_color('gray')
    ax.title.set_color('white')

def price_stat(items):
    """Main function to fetch data and create charts for all items"""
    all_figures = []
    item_donchtop_pairs = []
    all_stat = {}
    
    for item in items:
        print(f"Fetching data for {item}...")
        statistics = fetch_item_statistics(item)
        if statistics:
            all_stat[item] = statistics
        else:
            print(f"Data not found for {item}")
            continue
        dt = statistics.get("payload",0).get("statistics_closed",0).get("48hours",0)
        
        if dt!=0 and len(dt)>=1:
            dt = dt[-1].get("donch_top",0)
        else:
            dt = 0

        item_donchtop_pairs.append([item,dt])
    
    item_donchtop_pairs.sort(key=lambda x: -x[-1])
    return item_donchtop_pairs, all_stat

def draw_chart(item_dt, all_stat):
        for item,dt in item_dt:
            statistics = all_stat.get(item)
            if statistics:
                rank_data = extract_rank_data(statistics)
                fig = plot_item_charts(item, rank_data)
                # if fig:
                #     all_figures.append((item, fig))
                #     # Save individual figure
                #     filename = f"./chart/{item}.png"
                #     fig.savefig(filename, dpi=150, bbox_inches='tight', facecolor='#0d0d0d')
                #     print(f"Saved chart for {item}")
        
        # print(f"\nGenerated {len(all_figures)} charts")
        # print("Charts saved to current directory")