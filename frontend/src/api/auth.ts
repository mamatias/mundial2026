import client from './client'

export interface Token {
  access_token: string
  token_type: string
}

export interface LoginRequest {
  username: string
  password: string
}

export interface ChangePasswordRequest {
  current_password: string
  new_password: string
}

export interface UserOut {
  id: string
  username: string
  display_name: string | null
  created_at: string
}

export async function login(data: LoginRequest): Promise<Token> {
  const res = await client.post<Token>('/auth/login', data)
  return res.data
}

export async function changePassword(data: ChangePasswordRequest): Promise<UserOut> {
  const res = await client.post<UserOut>('/auth/change-password', data)
  return res.data
}
