#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 17 16:17:35 2025

@author: theo.cammisar
"""


import pandas as pd
import numpy as np
import yfinance as yf
import matplotlib.pyplot as plt
from scipy.stats import norm
import warnings

# Exemple 
start = "2015-01-01"
end = "2025-01-01"

ticker = ["7762.T", "7751.T", "5108.T"]

# 7762.T = Citizen Watch
# 7751.T = Canon
# 5808.T = Bridgestone

index = ["^N225"]

# N225 = Nikkei 225


#Extraction des données

df_nikkei = yf.download(tickers = index, start = start, end = end, auto_adjust = True)['Close']
df_stock = yf.download(tickers = ticker, start = start, end = end, auto_adjust = True)['Close']


#CAPM model OOP

class CAPM_model:
    
    def __init__(self, df_stock,df_nikkei, r):
        
        self.df_stock = df_stock
        self.df_nikkei = df_nikkei
        self.r = r
        
        # r : taux sans risque (risk-free interest rate)
        
        self.nikkei_return = self.df_nikkei.pct_change().dropna()
        
    def get_return(self,ticker):
            
        return self.df_stock[ticker].pct_change().dropna()
        
    def beta_ticker (self,ticker):
            
        stock_return = self.get_return(ticker)
        nikkei_return = self.nikkei_return
            
        #calcul du beta pour chaque action
         
        returns = pd.concat([stock_return, nikkei_return], axis=1).dropna()
        covariance = returns.cov().iloc[0,1]
        variance = returns.iloc[:,1].var()
        beta = covariance / variance
        
        self.beta = beta
            
        return float(beta)
    
    def expected_return(self,ticker):
        
        nikkei_return_mean = self.nikkei_return.mean()
        beta = self.beta_ticker(ticker)
        
        #calcul du rendement espéré
        
        exp_return = self.r + beta*(nikkei_return_mean - self.r) 
        
        return float(exp_return)
    
    def graph(self):

        #stock_beta = self.beta * self.df_stock['HONDA MOTOR']

        fig, ax = plt.subplots()
        ax.plot(self.df_nikkei.index, self.df_nikkei, linewidth = 1.1, color = 'red')
        
        for t in ticker:
            
            fig, ax1 = plt.subplots()
            ax1.plot(self.df_stock.index,self.df_stock[t], linewidth = 0.75, color = 'red')
            ax1.set_title(f"Cour de {t}")
        
        plt.show()
    
    def summary(self,ticker):
            
        data = []
            
        for t in ticker:
                
            beta = self.beta_ticker(t)
            exp_return = self.expected_return(t)
            data.append({'Ticker':t,
                         'Beta':beta,
                         'Expected return':exp_return})
                
        return pd.DataFrame(data)

CAPM1 = CAPM_model(df_stock,df_nikkei,0.05)
result = CAPM1.summary(ticker)
CAPM1.graph()
print(result)