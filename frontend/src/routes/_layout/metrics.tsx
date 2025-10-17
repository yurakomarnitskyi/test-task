import {
  Container,
  Heading,
  Text,
  Box,
  Spinner,
  Button,
  Code,
} from "@chakra-ui/react";
import { createFileRoute } from "@tanstack/react-router";
import { useQuery } from "@tanstack/react-query";

export const Route = createFileRoute("/_layout/metrics")({
  component: MetricsPage,
});

async function fetchMetrics() {
  const token = localStorage.getItem("access_token");
  if (!token) throw new Error("Not authenticated");
  const apiBase = (import.meta.env.VITE_API_URL as string) || "";
  const url = apiBase.replace(/\/$/, "") + "/api/v1/users/metrics";

  const res = await fetch(url, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });
  if (!res.ok) {
    const text = await res.text();
    throw new Error(`${res.status} ${res.statusText} ${text}`);
  }
  return res.json();
}

function MetricsPage() {
  const { data, isLoading, error, refetch } = useQuery({
    queryKey: ["metrics"],
    queryFn: fetchMetrics,
    enabled: !!localStorage.getItem("access_token"),
    retry: false,
  });

  return (
    <Container maxW="container.lg" py={10}>
      <Heading mb={4}>Metrics & Insights</Heading>
      <Text color="gray.600" mb={6}>
        Quick overview of application metrics. Only visible to admins and managers.
      </Text>

      {isLoading && (
        <Box textAlign="center" py={8}>
          <Spinner size="lg" />
          <Text mt={4}>Loading metrics…</Text>
        </Box>
      )}
      {error && String((error as any)?.message || error).includes("403") && (
        <Box mb={4} p={3} borderRadius="md" bg="indigo.50" border="1px solid" borderColor="indigo.100">
          <Text color="indigo.600" fontWeight="medium">Access denied - only admins and managers can view metrics.</Text>
        </Box>
      )}
      
      {!isLoading && !error && (
        <Box>
          <Button colorScheme="blue" mb={4} onClick={() => refetch()}>
            Refresh
          </Button>

          <Code display="block" whiteSpace="pre" p={4} borderRadius="md" bg="gray.50">
            {JSON.stringify(data ?? {}, null, 2)}
          </Code>
        </Box>
      )}
    </Container>
  );
}