export type RootStackParamList = {
  Login: undefined;
  Balance: undefined;
  SelectCard: { 
    amount: number; 
    accountId: string; 
  };
  CVV: { 
    selectedCard: any; 
    amount: number; 
    accountId: string; 
  };
  Loading: undefined;
  PaymentSuccess: { 
    paymentResult: any; 
    amount: number; 
  };
};