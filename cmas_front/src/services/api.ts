/**
 * Servicio API para comunicación con el backend CMAS
 */

const API_BASE_URL = 'http://127.0.0.1:8000/api/v1';

export interface LoginRequest {
  email: string;
  password: string;
}

export interface LoginResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
  user: {
    email: string;
    telephone: string;
    first_name: string;
    last_name: string;
    user_id: number;
    created_at: string;
  };
}

export interface Account {
  account_id: string;
  contract_number: string;
  alias: string;
  name: string;
  address: string;
  debt: number;
}

export interface Card {
  card_id: number;
  alias: string | null;
  brand: string;
  last_digit: string;
  exp_month: number;
  exp_year: number;
  status: string;
}

export interface Payment {
  payment_id: string;
  amount: number;
  status: string;
  transaction_id: string | null;
  date_time: string;
  account: Account;
  card: Card | null;
}

export interface BalanceResponse {
  user: LoginResponse['user'];
  accounts: Account[];
  cards: Card[];
  recent_payments: Payment[];
}

export interface PaymentRequest {
  account_id: string;
  card_id: number;
  amount: number;
  cvv: string;
}

export interface PaymentResponse {
  payment_id: string;
  amount: number;
  status: string;
  transaction_id: string | null;
  date_time: string;
  account: Account;
  card: Card;
}

class ApiService {
  private baseUrl: string;
  private accessToken: string | null = null;

  constructor() {
    this.baseUrl = API_BASE_URL;
  }

  setAccessToken(token: string) {
    this.accessToken = token;
  }

  private async makeRequest<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    const url = `${this.baseUrl}${endpoint}`;
    
    const headers: Record<string, string> = {
      'Content-Type': 'application/json',
      ...((options.headers as Record<string, string>) || {}),
    };

    if (this.accessToken) {
      headers.Authorization = `Bearer ${this.accessToken}`;
    }

    const config: RequestInit = {
      ...options,
      headers,
    };

    try {
      const response = await fetch(url, config);
      
      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || `HTTP ${response.status}: ${response.statusText}`);
      }

      return await response.json();
    } catch (error) {
      console.error(`API Error [${endpoint}]:`, error);
      throw error;
    }
  }

  // Autenticación
  async login(credentials: LoginRequest): Promise<LoginResponse> {
    return this.makeRequest<LoginResponse>('/auth/login', {
      method: 'POST',
      body: JSON.stringify(credentials),
    });
  }

  // Dashboard/Balance
  async getBalance(): Promise<BalanceResponse> {
    return this.makeRequest<BalanceResponse>('/dashboard/balance');
  }

  // Pagos
  async processPayment(payment: PaymentRequest): Promise<PaymentResponse> {
    return this.makeRequest<PaymentResponse>('/payments/process', {
      method: 'POST',
      body: JSON.stringify(payment),
    });
  }

  async getPaymentHistory(limit: number = 10): Promise<{ payments: Payment[]; total: number }> {
    return this.makeRequest<{ payments: Payment[]; total: number }>(`/payments/history?limit=${limit}`);
  }
}

export const apiService = new ApiService();