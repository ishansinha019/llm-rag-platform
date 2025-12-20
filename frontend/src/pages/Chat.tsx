import { useState } from "react";
import { useSelector } from "react-redux";
import { RootState } from "@/store/store";
import { addUserMessage, sendMessage } from "@/slices/chatSlices";
import { useAppDispatch } from "@/hooks/useAppDispatch";

import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Input } from "@/components/ui/input";

export default function Chat() {
  const dispatch = useAppDispatch();
  const { messages, loading } = useSelector(
    (state: RootState) => state.chat
  );

  const [input, setInput] = useState("");

  const handleSend = () => {
    if (!input.trim()) return;

    dispatch(addUserMessage(input));
    dispatch(sendMessage(input));
    setInput("");
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-background">
      <Card className="w-[450px] h-[600px] flex flex-col">
        <CardContent className="flex-1 p-4 space-y-3 overflow-y-auto">
          {messages.map((msg, idx) => (
            <div
              key={idx}
              className={`text-sm p-2 rounded-md max-w-[80%] ${
                msg.role === "user"
                  ? "ml-auto bg-primary text-primary-foreground"
                  : "mr-auto bg-muted"
              }`}
            >
              {msg.text}
            </div>
          ))}

          {loading && (
            <div className="text-sm text-muted-foreground">
              Assistant is typing...
            </div>
          )}
        </CardContent>

        <div className="p-4 border-t flex gap-2">
          <Input
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Ask something..."
            onKeyDown={(e) => e.key === "Enter" && handleSend()}
          />
          <Button onClick={handleSend} disabled={loading}>
            Send
          </Button>
        </div>
      </Card>
    </div>
  );
}
