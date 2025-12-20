import { createSlice, createAsyncThunk } from "@reduxjs/toolkit";
import { postChat } from "../lib/api";

export interface Message {
  role: "user" | "assistant";
  text: string;
}

interface ChatState {
  messages: Message[];
  loading: boolean;
  error?: string;
}

const initialState: ChatState = {
  messages: [],
  loading: false,
};

export const sendMessage = createAsyncThunk(
  "chat/sendMessage",
  async (question: string, { rejectWithValue }) => {
    try {
      const data = await postChat(question);
      return data.answer;
    } catch (err: any) {
      return rejectWithValue(err.message);
    }
  }
);

const chatSlice = createSlice({
  name: "chat",
  initialState,
  reducers: {
    addUserMessage(state, action) {
      state.messages.push({
        role: "user",
        text: action.payload,
      });
    },
    clearChat(state) {
      state.messages = [];
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(sendMessage.pending, (state) => {
        state.loading = true;
      })
      .addCase(sendMessage.fulfilled, (state, action) => {
        state.messages.push({
          role: "assistant",
          text: action.payload,
        });
        state.loading = false;
      })
      .addCase(sendMessage.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload as string;
      });
  },
});

export const { addUserMessage, clearChat } = chatSlice.actions;
export default chatSlice.reducer;
