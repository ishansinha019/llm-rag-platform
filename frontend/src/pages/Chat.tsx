import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Input } from "@/components/ui/input";

export default function Chat() {
  return (
    <div className="min-h-screen flex items-center justify-center bg-background">
      <Card className="w-[400px]">
        <CardContent className="space-y-4 p-6">
          <h1 className="text-xl font-semibold">LLM Chat</h1>
          <Input placeholder="Ask something..." />
          <Button className="w-full">Send</Button>
        </CardContent>
      </Card>
    </div>
  );
}
