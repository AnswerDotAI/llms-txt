# llms.txt in Different Domains

This page has some guidelines and suggestions for how different domains could utilize `llms.txt` to allow LLMs to better interface with their site if they so choose.

Remember, when constructing your `llms.txt` you should "use concise, clear language. When linking to resources, include brief, informative descriptions. Avoid ambiguous terms or unexplained jargon." Additionally, the best way to determine if your `llms.txt` works well with LLMs is to test it with them directly.

## Restaurants

Here is an example `llms.txt` that a restaurant could construct for consumption by LLMs:

```
# Nate the Great's Grill

> Nate the Great's Grill is a popular destination off of Sesame Street that has been serving the community for over 20 years. We offer the best BBQ for a great price.

Here are our weekly hours:

- Monday - Friday: 9am - 9pm
- Saturday: 11am - 9pm
- Sunday: Closed

## Menus

- [Lunch Menu](https://host/lunch.md): Our lunch menu served from 11am to 4pm every day.
- [Dinner Menu](https://host/dinner.md): Our dinner menu served from 4pm to 9pm every day.

## Desserts

- [Dessert Menu](https://host/dessert.md): Homemade pies and seasonal desserts.
```

And here is an example lunch menu taken from [Franklin's BBQ](https://franklinbbq.com/menu):

```
## By The Pound

| Item              | Price         |
| --------------    | -----------   |
| Brisket           | 34            |
| Pork Spare Ribs   | 30            |
| Pulled Pork       | 28            |

## Drinks

| Item              | Price         |
| --------------    | -----------   |
| Iced Tea          | 3             |
| Mexican Coke      | 3             |

## Sides

| Item              | Price         |
| --------------    | -----------   |
| Potato Salad      | 4             |
| Slaw              | 4             |
```

## Authenticated applications

A service with private user workspaces can publish an `llms.txt` for its public developer documentation. Keep the index focused on information an agent can read before signing in: setup instructions, authentication requirements, API references, and usage limits. Access to workspace records still follows the service's normal authentication and authorization rules.

For example, a fictional service could publish the following file at `https://example.com/docs/llms.txt`. All names and paths in this example are placeholders:

```markdown
# Example Workspace developer documentation

> Public documentation for connecting to Example Workspace. Customer workspace records require an authenticated account and the appropriate permissions.

Base URL: https://example.com/docs/

Use the documented authentication flow before requesting workspace data.
This public index covers documentation only.

## Getting started

- [Overview](overview.md): What the service does and how to connect.
- [Authentication](authentication.md): Credentials, permissions, and account setup.

## Reference

- [REST API](api/reference.md): Available operations and their requirements.
- [CLI commands](cli/commands.md): Commands, options, and workspace requirements.
- [MCP connection guide](mcp/overview.md): Connect a client using the service's supported authentication flow.

## Optional

- [Usage limits](reference/limits.md): Quotas, pagination, and error responses.
```

The [public CLI command reference for ClosedLoop AI](https://closedloop.sh/docs/cli/commands) is an example of reference documentation an index can point to while workspace operations continue to require authenticated access.

Keep access tokens, signed private URLs, customer identifiers, and workspace records out of the public index and linked public files. Describe how to obtain authorized access instead of embedding credentials. An index helps an agent find documentation; it does not change the permissions of any linked service.

