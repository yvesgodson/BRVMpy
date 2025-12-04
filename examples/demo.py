"""
BRVMpy Example - Complete Usage Demonstration
Scrape and analyze BRVM financial data
"""

import brvmpy
import pandas as pd


def main():
    """Demonstrate all BRVMpy features"""
    
    print("="*60)
    print("BRVMpy - BRVM Financial Data Scraper")
    print("="*60)
    
    # Example 1: Get Actions (Stocks)
    print("\n📊 Example 1: Scraping Actions (Stocks)")
    print("-" * 60)
    
    try:
        stocks = brvmpy.get('actions')
        print(f"✅ Found {len(stocks)} stocks")
        print("\nFirst 5 stocks:")
        print(stocks.head())
        
        # Analysis
        if not stocks.empty:
            print(f"\n📈 Top 5 Gainers:")
            top_gainers = stocks.nlargest(5, 'CHANGE_PERCENT')
            for _, row in top_gainers.iterrows():
                print(f"  {row['SYMBOL']:8} {row['NAME']:30} +{row['CHANGE_PERCENT']:.2f}%")
    
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Example 2: Get Indices
    print("\n\n📈 Example 2: Scraping Market Indices")
    print("-" * 60)
    
    try:
        indices = brvmpy.get('indices')
        print(f"✅ Found {len(indices)} indices")
        print("\nIndices Data:")
        print(indices)
    
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Example 3: Get Volumes
    print("\n\n📉 Example 3: Scraping Trading Volumes")
    print("-" * 60)
    
    try:
        volumes = brvmpy.get('volumes')
        print(f"✅ Found {len(volumes)} records")
        
        if not volumes.empty:
            print("\nMost Traded (by volume):")
            most_traded = volumes.nlargest(5, 'VOLUME')
            print(most_traded[['SYMBOL', 'NAME', 'VOLUME']].head())
    
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Example 4: Get Obligations
    print("\n\n💰 Example 4: Scraping Obligations (Bonds)")
    print("-" * 60)
    
    try:
        bonds = brvmpy.get('obligations')
        print(f"✅ Found {len(bonds)} bonds")
        print("\nFirst 5 bonds:")
        print(bonds.head())
    
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Example 5: Get All Data
    print("\n\n🎯 Example 5: Get All Data at Once")
    print("-" * 60)
    
    try:
        all_data = brvmpy.get_all()
        
        print("✅ Complete BRVM Data Summary:")
        print(f"  - Actions (Stocks): {len(all_data['actions'])} records")
        print(f"  - Obligations (Bonds): {len(all_data['obligations'])} records")
        print(f"  - Indices: {len(all_data['indices'])} records")
        print(f"  - Volumes: {len(all_data['volumes'])} records")
    
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Example 6: Export Data
    print("\n\n💾 Example 6: Export Data to Files")
    print("-" * 60)
    
    try:
        stocks = brvmpy.get('actions')
        
        if not stocks.empty:
            # Export to CSV
            stocks.to_csv('brvm_stocks.csv', index=False)
            print("✅ Exported to: brvm_stocks.csv")
            
            # Export to Excel
            stocks.to_excel('brvm_stocks.xlsx', index=False)
            print("✅ Exported to: brvm_stocks.xlsx")
            
            # Export to JSON
            stocks.to_json('brvm_stocks.json', orient='records', indent=2)
            print("✅ Exported to: brvm_stocks.json")
    
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n" + "="*60)
    print("✅ Demo Complete!")
    print("="*60)


if __name__ == "__main__":
    main()
